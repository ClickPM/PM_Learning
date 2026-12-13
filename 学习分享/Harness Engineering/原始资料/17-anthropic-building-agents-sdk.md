---
title: "Building Agents with the Claude Agent SDK"
source: https://claude.com/blog/building-agents-with-the-claude-agent-sdk
author: Anthropic
date: 2025
category: framework
---

# Building Agents with the Claude Agent SDK

## Overview

The Claude Agent SDK (formerly Claude Code SDK) is a developer toolkit enabling construction of autonomous agents powered by Claude. The platform provides agents with computer access capabilities — file manipulation, command execution, and iterative refinement.

## Core Design Philosophy

"Claude needs the same tools that programmers use every day." This includes file discovery, code editing, linting, execution, debugging, and iterative problem-solving.

## Agent Loop Architecture

1. **Gather Context** — Retrieve and organize relevant information
2. **Take Action** — Execute tasks using available tools
3. **Verify Work** — Evaluate outputs and self-correct
4. **Iterate** — Refine approach based on feedback

## Key Capabilities

### Context Management
- **Agentic Search**: bash utilities (grep, tail) to intelligently extract information from large files
- **File System Organization**: Folder structure as context engineering
- **Subagents**: Parallel processing with isolated context windows
- **Compaction**: Automatic conversation summarization during extended operations

### Execution Tools
- **Custom Tools**: Primary action interfaces designed for context efficiency
- **Bash/Scripts**: Flexible computer access
- **Code Generation**: Precise, composable outputs
- **Model Context Protocol (MCP)**: Standardized third-party integrations

### Verification Methods
- **Rules-Based Feedback**: Explicit validation against criteria
- **Visual Feedback**: Screenshots and renders for UI verification
- **LLM Judgment**: Secondary model evaluation for fuzzy criteria

## Implementation Guidance

Key evaluation questions:
- "Does it have the right tools for the job?"
- Is missing information affecting task comprehension?
- Could formal rules address repeated failures?
- Could expanded tool diversity enable alternative approaches?

Build representative test sets based on actual usage patterns for programmatic evaluation and continuous iteration.
