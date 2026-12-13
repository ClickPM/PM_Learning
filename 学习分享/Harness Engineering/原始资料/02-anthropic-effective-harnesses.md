---
title: "Effective Harnesses for Long-Running Agents"
source: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
author: Justin Young
date: 2025-11-26
---

# Effective Harnesses for Long-Running Agents

**Published:** November 26, 2025
**Author:** Justin Young

## Overview

This article addresses a critical challenge in AI agent development: maintaining consistent progress across multiple context windows. The research demonstrates how Claude Agent SDK can be enhanced to work effectively on complex tasks spanning hours or days.

## Core Problem

Long-running agents face a fundamental issue: "each new session begins with no memory of what came before." The article uses the metaphor of a software project where engineers working in shifts have no knowledge of previous work, illustrating why agents need mechanisms to bridge sessions despite limited context windows.

## Two-Part Solution

### 1. Initializer Agent

The first session uses a specialized prompt to establish:
- An `init.sh` script for environment setup
- A `claude-progress.txt` file documenting agent actions
- Initial git commits showing added files

### 2. Coding Agent

Subsequent sessions focus on incremental progress while maintaining "clean state" code—orderly, well-documented, and merger-ready.

## Environment Management

### Feature List

The initializer creates a comprehensive JSON file with 200+ features marked as "failing." Rather than attempting everything simultaneously, agents work through features systematically. The approach uses JSON specifically because "the model is less likely to inappropriately change or overwrite JSON files compared to Markdown files."

### Incremental Progress

Agents work on single features, using git commits with descriptive messages. This prevents the "one-shot" failure mode where agents attempt complete implementation in one session.

### Testing

Claude performs end-to-end browser testing using Puppeteer MCP tools. Direct testing improved performance significantly, though limitations remain with browser-native modals.

## Startup Procedure

Each session begins with:
1. Running `pwd` to confirm working directory
2. Reading git logs and progress files
3. Selecting the highest-priority incomplete feature

An `init.sh` script starts development servers automatically, enabling quick verification that basic functionality remains intact.

## Common Failure Modes and Solutions

| Problem | Initializer Behavior | Coding Agent Behavior |
|---------|--------------------|--------------------|
| Early victory declarations | Create comprehensive feature list | Only mark features "passing" after testing |
| Undocumented progress | Write git repo and progress notes | Read progress files and run basic tests before/after work |
| Premature feature completion | Establish feature specifications | Self-verify all features thoroughly |
| Setup confusion | Write `init.sh` script | Start sessions reading initialization script |

## Future Directions

Open questions remain about whether single agents perform optimally versus multi-agent architectures featuring specialized testing, QA, or cleanup agents. The current approach targets web app development; applicability to scientific research and financial modeling requires further exploration.

## Acknowledgments

Written by Justin Young with contributions from David Hershey, Prithvi Rajasakeran, Jeremy Hadfield, Naia Bouscal, and others. The work involved teams across Anthropic focused on autonomous software engineering capabilities.
