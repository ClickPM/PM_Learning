---
title: "Writing Effective Tools for Agents — With Agents"
source: https://www.anthropic.com/engineering/writing-tools-for-agents
author: Ken Aizawa
date: 2025-09-11
---

# Writing Effective Tools for Agents — With Agents

**Published:** September 11, 2025
**Written by:** Ken Aizawa

## Overview

This engineering article explores how to develop high-quality tools for AI agents using iterative, evaluation-driven approaches. The piece emphasizes that "agents are only as effective as the tools we give them" and demonstrates techniques for optimizing tool performance through systematic testing and Claude-assisted refinement.

## What is a Tool?

The article distinguishes tools as a new software category bridging deterministic systems and non-deterministic agents. Unlike traditional function calls that produce identical outputs consistently, tools must accommodate variable agent behaviors—agents might hallucinate, misunderstand instructions, or pursue alternative strategies.

## How to Write Tools

The recommended workflow involves three stages:

### Building Prototypes

- Use Claude Code with API documentation (ideally in `llms.txt` format)
- Wrap tools in local MCP servers or Desktop extensions for testing
- Connect via `claude mcp add <name> <command>` command
- Test manually and gather user feedback

### Running Evaluations

- Generate realistic evaluation tasks requiring multiple tool calls
- Create verifiable outcomes paired with prompts
- Run programmatically using simple agentic loops
- Collect metrics beyond accuracy: runtime, token consumption, error rates
- Use interleaved thinking for deeper analysis

Example strong evaluation task: "Schedule a meeting with Jane next week to discuss our latest Acme Corp project. Attach the notes from our last project planning meeting and reserve a conference room."

### Collaborating with Agents

- Paste evaluation transcripts into Claude Code for analysis
- Let Claude identify issues and suggest improvements
- Use held-out test sets to prevent overfitting

## Core Principles for Effective Tools

### Choosing the Right Tools

More tools don't guarantee better outcomes. Rather than wrapping all API endpoints, design tools for agent affordances. Agents have limited context, so a `search_contacts` tool is preferable to `list_contacts`. Tools should consolidate related operations—for example, implementing `schedule_event` rather than separate `list_users`, `list_events`, and `create_event` tools.

### Namespacing

Group related tools under common prefixes (e.g., `asana_search`, `asana_projects_search`) to help agents select appropriate tools and reduce decision errors.

### Returning Meaningful Context

Prioritize human-interpretable fields (`name`, `image_url`) over technical identifiers (`uuid`, `mime_type`). Use semantic naming to reduce hallucinations. Offer a `response_format` enum parameter allowing agents to choose between "detailed" (206 tokens) and "concise" (72 tokens) responses.

### Token Optimization

Implement pagination, filtering, and truncation with sensible defaults. Provide helpful instructions steering agents toward efficient searches. Claude Code restricts tool responses to 25,000 tokens by default.

### Prompt Engineering Tool Descriptions

Small refinements yield dramatic improvements. Describe tools as you would to a new team member, making implicit context explicit. Use unambiguous parameter names—`user_id` rather than `user`. Clear descriptions significantly improved Claude Sonnet 3.5's performance on SWE-bench Verified.

## Real-World Results

The article includes performance graphs showing dramatic improvements when internal Slack and Asana tools were optimized with Claude assistance, demonstrating the practical value of this systematic approach.

## Key Takeaway

Effective agent tools require thinking beyond traditional software development. Success comes through "evaluation-driven process" where tools are intentionally designed, context-efficient, combinable, and well-described.
