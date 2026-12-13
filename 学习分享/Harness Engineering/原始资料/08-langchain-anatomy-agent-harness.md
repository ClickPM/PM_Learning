---
title: "The Anatomy of an Agent Harness"
source: https://blog.langchain.com/the-anatomy-of-an-agent-harness/
author: LangChain
date: 2026-03
category: framework
---

# The Anatomy of an Agent Harness

## Core Equation

**Agent = Model + Harness**

A harness is defined as "every piece of code, configuration, and execution logic that isn't the model itself."

## Foundational Elements

- System prompts and tool descriptions
- Infrastructure (filesystem, sandbox, browser)
- Orchestration logic for subagents
- Hooks and middleware for execution control

## Critical Primitives

### 1. Filesystems
Enable durable storage, context management, and multi-agent collaboration through shared workspaces.

### 2. Bash + Code Execution
Provide general-purpose problem-solving without pre-designed tools, allowing models to write and execute code autonomously.

### 3. Sandboxes
Create safe, isolated execution environments with pre-configured tooling and security controls.

### 4. Memory Systems
Support continual learning through standard files like AGENTS.md that persist knowledge across sessions.

### 5. Context Management
Address context rot through:
- Compaction
- Tool output offloading
- Progressive skill disclosure

### 6. Long-Horizon Execution
Enable complex autonomous work via:
- Filesystems
- Ralph Loops
- Planning
- Self-verification mechanisms

## Future Direction

Harness and model training increasingly co-evolve, though optimizing harnesses independently remains valuable. As models become more capable, some harness functionality will migrate into models themselves, yet "harness engineering will continue to be useful for building good agents."
