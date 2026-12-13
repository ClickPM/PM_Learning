---
title: "Introducing Advanced Tool Use"
source: https://www.anthropic.com/engineering/advanced-tool-use
author: Anthropic
date: 2025-11
category: tool-design
---

# Advanced Tool Use for AI Agents

## Overview

Three beta features enabling Claude to discover, learn, and execute tools dynamically. Addresses: context bloat from tool definitions, inefficient intermediate result handling, and parameter errors.

## Three Core Features

### 1. Tool Search Tool (Dynamic Discovery)

**Problem:** Large tool libraries consume excessive tokens. A five-server setup consumed ~55K tokens before conversations began.

**Solution:** Dynamic on-demand discovery with `defer_loading: true`. Only tools actually needed get loaded.

**Results:**
- Context consumption reduced from ~77K to ~8.7K tokens — **85% reduction**
- Opus 4 accuracy: 49% → 74%
- Opus 4.5: 79.5% → 88.1%

**Best for:** Systems with 10+ tools where definitions exceed 10K tokens.

### 2. Programmatic Tool Calling (Code Execution)

**Problem:** Each tool invocation requires full inference passes. Intermediate results pollute context (e.g., 10MB log analyzed entirely for a summary).

**Solution:** Claude orchestrates tools through Python code in sandboxed environments. Tool results process outside Claude's context, only final outputs returned.

**Results:**
- Token usage dropped **37%** (43,588 → 27,297)
- GIA benchmark: 46.5% → 51.2%

**Best for:** Large datasets, multi-step workflows with 3+ dependent calls, parallel operations.

### 3. Tool Use Examples

**Problem:** JSON schemas define structural validity but cannot express usage patterns, API conventions, or parameter correlations.

**Solution:** Concrete examples alongside schemas. Three examples for a ticket creation tool demonstrate date formats, ID conventions, nested structures.

**Results:** Accuracy improved **72% → 90%** on complex parameter handling.

## Strategic Layering

Start with the biggest bottleneck:
1. Tool Search Tool → context bloat
2. Programmatic Tool Calling → large intermediate results
3. Tool Use Examples → parameter errors

## Key Takeaway

These features transition tool use from simple function calling toward intelligent orchestration, enabling agents to work across hundreds of tools while maintaining efficiency.
