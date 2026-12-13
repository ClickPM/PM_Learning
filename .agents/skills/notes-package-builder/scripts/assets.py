#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Image pipeline: localise, convert to WebP, rename to a content hash.

The published site serves every article image from /notes/<series>/<name>, so an
image has to exist inside the series it is referenced from, be WebP, and carry a
lowercase filename the routing layer can match. Anything else is a broken image
on the live page -- which is why this module is strict rather than forgiving.
"""

from __future__ import annotations

import hashlib
import io
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Iterable, Optional

from PIL import Image, ImageSequence

# The site refuses SVG (an SVG is an executable document served same-origin).
ALLOWED_SOURCE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"}
UNSUPPORTED_BUT_REPORTED = {".svg"}


def _resize(img: Image.Image, max_width: int) -> Image.Image:
    """Downscale to max_width, preserving aspect ratio; never upscale."""
    if max_width <= 0 or img.width <= max_width:
        return img.copy()
    height = max(1, round(img.height * max_width / img.width))
    return img.resize((max_width, height), Image.Resampling.LANCZOS)


def to_webp(data: bytes, *, max_width: int = 1600, quality: int = 82) -> bytes:
    """Convert any Pillow-readable image to WebP, animating GIFs included."""
    with Image.open(io.BytesIO(data)) as im:
        if getattr(im, "is_animated", False):
            frames: list[Image.Image] = []
            durations: list[int] = []
            for frame in ImageSequence.Iterator(im):
                frames.append(_resize(frame.convert("RGBA"), max_width))
                durations.append(frame.info.get("duration", im.info.get("duration", 100)))
            buf = io.BytesIO()
            frames[0].save(
                buf, "WEBP",
                save_all=True, append_images=frames[1:], duration=durations,
                loop=im.info.get("loop", 0), quality=quality, method=6,
            )
            return buf.getvalue()

        mode = "RGBA" if "A" in im.getbands() else "RGB"
        frame = _resize(im.convert(mode), max_width)
        buf = io.BytesIO()
        frame.save(buf, "WEBP", quality=quality, method=6)
        return buf.getvalue()


def is_webp(data: bytes) -> bool:
    return len(data) >= 12 and data[:4] == b"RIFF" and data[8:12] == b"WEBP"


def fetch(url: str, timeout: int = 30, max_bytes: int = 24 * 1024 * 1024) -> Optional[bytes]:
    """Best-effort download. Returns None on any failure.

    External images are the one part of the pipeline that depends on somebody
    else's server, so failure is expected and handled by the caller (the
    reference is left as the original http(s) URL instead of being dropped).
    """
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 notes-package-builder/1.0"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            data = resp.read(max_bytes + 1)
        return None if len(data) > max_bytes else data
    except Exception:
        return None


class AssetStore:
    """Writes WebP assets into <series>/assets/ and hands back their names.

    Names are the first 16 hex chars of the WebP sha256. Two consequences worth
    knowing: identical images dedupe automatically even across chapters, and the
    same image used by two different series is stored twice (assets are addressed
    by series, so they cannot be shared).
    """

    def __init__(
        self,
        series_asset_dirs: dict[str, Path],
        *,
        max_width: int = 1600,
        quality: int = 82,
        max_bytes: int = 4 * 1024 * 1024,
        localize_external: bool = True,
        remote_urls: Iterable[str] = (),
        workers: int = 8,
    ) -> None:
        self.series_asset_dirs = series_asset_dirs
        self.max_width = max_width
        self.quality = quality
        self.max_bytes = max_bytes
        self.localize_external = localize_external
        self.written: dict[tuple[str, str], str] = {}
        self.remote_ok: dict[str, bool] = {}
        self._remote_raw: dict[str, Optional[bytes]] = {}
        self.warnings: list[str] = []

        if localize_external and remote_urls:
            urls = sorted(set(remote_urls))
            print(f"[INFO] downloading {len(urls)} external image(s)")
            with ThreadPoolExecutor(max_workers=workers) as pool:
                jobs = {pool.submit(fetch, u): u for u in urls}
                for future in as_completed(jobs):
                    self._remote_raw[jobs[future]] = future.result()
            ok = sum(1 for v in self._remote_raw.values() if v is not None)
            print(f"[INFO] external images: {ok} downloaded, {len(urls) - ok} failed")
            for url, data in self._remote_raw.items():
                if data is None:
                    self.warnings.append(f"external image unreachable, kept as external URL: {url}")

    # -------------------------------------------------------------- internals

    def _store(self, webp: bytes, series_slug: str) -> Optional[str]:
        if len(webp) > self.max_bytes:
            self.warnings.append(f"asset exceeds {self.max_bytes} bytes after conversion, dropped ({series_slug})")
            return None
        digest = hashlib.sha256(webp).hexdigest()[:16]
        name = f"{digest}.webp"
        key = (series_slug, digest)
        if key not in self.written:
            assets = self.series_asset_dirs[series_slug] / "assets"
            assets.mkdir(parents=True, exist_ok=True)
            (assets / name).write_bytes(webp)
            self.written[key] = name
        return name

    def _convert(self, data: bytes, series_slug: str, origin: str) -> Optional[str]:
        try:
            webp = to_webp(data, max_width=self.max_width, quality=self.quality)
        except Exception as exc:
            self.warnings.append(f"not convertible to WebP ({origin}): {exc}")
            return None
        return self._store(webp, series_slug)

    # ---------------------------------------------------------------- public

    def local(self, path: Path, series_slug: str) -> Optional[str]:
        """Store a file that lives next to the source document."""
        if path.suffix.lower() in UNSUPPORTED_BUT_REPORTED:
            self.warnings.append(f"SVG is not accepted by the site, dropped: {path}")
            return None
        if path.suffix.lower() not in ALLOWED_SOURCE_SUFFIXES:
            self.warnings.append(f"unsupported image type, dropped: {path}")
            return None
        try:
            data = path.read_bytes()
        except OSError as exc:
            self.warnings.append(f"unreadable image, dropped: {path}: {exc}")
            return None
        # Already-WebP files are re-encoded rather than passed through, so the
        # width cap and the quality setting apply uniformly.
        return self._convert(data, series_slug, str(path))

    def remote(self, url: str, series_slug: str) -> Optional[str]:
        """Store a downloaded external image. None means "keep the URL as-is"."""
        if not self.localize_external:
            return None
        data = self._remote_raw.get(url)
        if data is None:
            return None
        name = self._convert(data, series_slug, url)
        self.remote_ok[url] = name is not None
        return name

    def stats(self) -> dict:
        return {
            "written": len(self.written),
            "externalLocalized": sum(1 for v in self.remote_ok.values() if v),
            "warnings": len(self.warnings),
        }
