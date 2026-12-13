---
title: "Equipping Agents for the Real World with Agent Skills"
source: https://claude.com/blog/equipping-agents-for-the-real-world-with-agent-skills
author: Anthropic
date: 2025
category: best-practice
---

# Agent Skills: Equipping AI Agents for Real-World Work

## Overview

Anthropic introduced **Agent Skills**, a structured approach to extending Claude's capabilities with domain-specific expertise. "Claude is powerful, but real work requires procedural knowledge and organizational context."

Skills function as organized directories containing instructions, scripts, and resources that agents can dynamically discover and load.

## Core Architecture

### The SKILL.md Foundation

Each skill requires a `SKILL.md` file with YAML frontmatter:
- **name**: Identifier for the skill
- **description**: Purpose and scope

"This metadata is the first level of progressive disclosure: it provides just enough information for Claude to know when each skill should be used without loading all of it into context."

### Progressive Disclosure Pattern (Three Tiers)

1. **Metadata Level** — Skill name and description loaded at startup (~80 tokens per skill)
2. **Core Content** — Full SKILL.md loaded when Claude determines relevance
3. **Supplementary Resources** — Additional files (reference.md, forms.md) loaded contextually

This design prevents token waste by allowing Claude to access only immediately necessary information.

## Practical Implementation

### Code Execution Integration
Skills can bundle executable code, enabling Claude to run deterministic operations without loading scripts into context.

### Real-World Example: PDF Skills
Claude's document editing capability leverages a PDF skill enabling form field extraction, PDF manipulation, and form completion workflows.

## Development Guidelines

- Identify capability gaps through representative task evaluation
- Structure content hierarchically, splitting unwieldy files
- Keep the skill's name and description precise for accurate triggering
- Monitor real-world usage patterns and iterate accordingly

"Ask Claude to capture its successful approaches and common mistakes into reusable context and code within a skill."

### Security Considerations
Organizations should install skills exclusively from trusted sources. Audit bundled code, dependencies, and external network connections before deployment.

## Platform Availability
Agent Skills supported across: Claude.ai, Claude Code, Claude Agent SDK, Claude Developer Platform

## Future Trajectory
Near-term: expanded skill lifecycle tooling for creation, editing, discovery, and sharing. Longer-term: agents autonomously creating and refining skills based on behavioral patterns.
