---
title: "Context Engineering for Coding Agents"
source: https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html
author: Birgitta Böckeler
date: 2026-02-05
---

# Context Engineering for Coding Agents

**Author:** Birgitta Böckeler
**Date:** February 5, 2026
**Series:** Exploring Gen AI

## Overview

Böckeler defines context engineering as "curating what the model sees so that you get a better result." For coding agents, this involves configuration features and conceptual workflows that enhance AI assistant effectiveness.

## Main Context Categories

### Reusable Prompts

Reusable prompts comprise two types:

- **Instructions**: Directives for specific tasks (e.g., "Write an E2E test in the following way...")
- **Guidance**: General conventions agents should follow (e.g., "Always write independent tests")

### Context Interfaces

Context interfaces describe how agents access additional information:

- **Tools** (bash commands, file searching)
- **MCP Servers** (custom programs providing data/actions)
- **Skills** (on-demand resources loaded when relevant)

### Files in Workspace

Files in workspace serve as powerful context through codebase understanding, particularly when designed with AI-friendliness in mind.

## Key Decision Framework

Context loading depends on three approaches:

- **LLM-controlled**: Unsupervised operation with uncertainty
- **Human-controlled**: Manual invocation via commands
- **Agent software**: Deterministic triggering at specific lifecycle points

## Size Management Principle

Böckeler emphasizes building context gradually rather than "indiscriminately dump[ing] information." Tool transparency about context allocation is crucial, as excessive context reduces agent effectiveness and increases costs.

## Claude Code Features (January 2026)

| Feature | Type | Trigger | Use Case |
|---------|------|---------|----------|
| CLAUDE.md | Guidance | Always loaded | Project-wide conventions |
| Rules | Guidance | Path-based | Scoped guidance (e.g., TypeScript files) |
| Skills | Mixed | LLM or human | Lazy-loaded relevant resources |
| Subagents | Instructions + config | LLM or human | Specialized tasks in separate contexts |
| MCP Servers | Programs | LLM | API/tool access |
| Hooks | Scripts | Lifecycle events | Deterministic automation |

## Critical Caveat

Despite terminology suggesting control, context engineering ultimately depends on LLM interpretation. Böckeler warns against phrases like "ensure" or "prevent hallucinations," emphasizing that "we can never be certain of anything" with LLMs—requiring probabilistic thinking and appropriate human oversight.

## Sharing Challenges

Effective context sharing requires similar contexts between sharer/receiver, iterative rather than copy-pasted construction, and awareness of instruction overlap to avoid contradictions.

---

## Related Documents

- [[24-fowler-context-engineering-coding-agents|Martin Fowler - Context Engineering for Coding Agents]]
- Source: https://martinfowler.com/articles/exploring-gen-ai/context-engineering-coding-agents.html

---
