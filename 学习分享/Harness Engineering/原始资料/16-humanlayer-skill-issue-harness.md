---
title: "Skill Issue: Harness Engineering for Coding Agents"
source: https://www.humanlayer.dev/blog/skill-issue-harness-engineering-for-coding-agents
author: Kyle (HumanLayer)
date: 2026
category: best-practice
---

# Skill Issue: Harness Engineering for Coding Agents

## Core Thesis

Rather than waiting for superior AI models, teams should focus on getting maximum performance from today's models by configuring their agent's harness effectively. "It's not a model problem. It's a configuration problem."

## Key Definition

> coding agent = AI model(s) + harness

The harness = the agent's runtime and peripherals — how it interacts with its environment.

## Main Configuration Points

### CLAUDE.md & AGENTS.md Files
- Markdown files injected into the agent's system prompt
- Should be concise (HumanLayer's is under 60 lines)
- Avoid auto-generation; craft carefully with progressive disclosure

### MCP Servers
- Extend capabilities beyond file I/O and bash
- Tool descriptions are injected into system prompts
- Too many tools push agents into the "dumb zone" by inflating context
- Use existing CLIs when available instead of redundant MCP servers

### Skills
- Enable progressive disclosure of knowledge
- Activated skills load SKILL.md files as user messages
- Can bundle multiple markdown files with different information levels

### Sub-Agents
- Function as "context firewalls" for isolated task execution
- Prevent intermediate noise from accumulating in parent threads
- Support cost control via cheaper models for discrete tasks
- Ideal for research, codebase exploration, pattern analysis

### Hooks
- Automate events at specific lifecycle points
- Enable notifications, approvals, integrations, verification
- Can surface errors without polluting agent context

### Back-Pressure Mechanisms
- Typechecks, tests, coverage reporting for agents to verify work
- Must be context-efficient — surface only errors, not full output

## Supporting Research

Chroma's context rot research shows performance degrades at longer context lengths, particularly with low semantic similarity. This supports sub-agents and careful context management.

## Practical Guidance

- Start simple, add configuration only when agents actually fail
- Optimize for iteration speed rather than first-attempt success
- Distribute battle-tested configurations team-wide
- Carefully pare down exposed capabilities once needs are understood

## Closing Insight

> "The model is probably fine. It's just a skill issue."
