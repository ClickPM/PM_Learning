---
title: "Effective Context Engineering for AI Agents"
source: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
author: "Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield"
date: 2025-09-29
---

# Effective Context Engineering for AI Agents

**Published:** September 29, 2025
**Authors:** Anthropic's Applied AI team: Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, and Jeremy Hadfield

## Overview

This article explores how to strategically manage the limited context window available to large language models (LLMs) when building AI agents. The authors argue that "context engineering" represents an evolution beyond traditional prompt engineering, requiring developers to think holistically about what information to include at each inference step.

## Key Concepts

### Context vs. Prompt Engineering

The distinction centers on scope. Prompt engineering focuses on crafting individual instructions, while context engineering addresses "the set of strategies for curating and maintaining the optimal set of tokens (information) during LLM inference." This broader approach becomes essential as AI systems move from single-turn tasks to multi-step agent operations spanning longer timeframes.

### Context Rot and Attention Budget

Research demonstrates that model performance degrades as context window size increases—a phenomenon researchers call "context rot." Models possess an "attention budget" depleted by each additional token. This architectural limitation stems from the transformer design, where every token must attend to every other token, creating n² relationships for n tokens. Longer sequences are less common in training data, leaving models with "fewer specialized parameters for context-wide dependencies."

## Effective Context Architecture

### System Prompts

Optimal system prompts achieve "the right altitude"—specific enough to guide behavior clearly, yet flexible enough to allow model reasoning. Engineers should avoid two extremes: hardcoded brittle logic versus vague high-level guidance that assumes shared understanding. The recommendation is to organize prompts into labeled sections using XML tags or Markdown headers.

### Tools

Well-designed tools should be "self-contained, robust to error, and extremely clear with respect to their intended use." Minimal, non-overlapping tool sets prevent ambiguous decision-making. One common failure involves bloated toolsets that leave agents uncertain about which tool to deploy.

### Examples and Few-Shot Prompting

Rather than exhaustive edge case lists, developers should curate "diverse, canonical examples that effectively portray the expected behavior" of the agent. The principle suggests that "examples are the pictures worth a thousand words" for LLMs.

## Runtime Context Retrieval

### Just-In-Time Loading

Instead of pre-loading all potentially relevant data, sophisticated agents maintain lightweight references (file paths, URLs, stored queries) and retrieve information dynamically using tools. This approach mirrors human cognition—we don't memorize entire repositories but instead use indexing systems to access information on demand.

### Progressive Disclosure

Autonomous navigation enables agents to "incrementally discover relevant context through exploration." File metadata, naming conventions, and timestamps provide signals that guide both human and agent understanding about information purpose and relevance.

### Hybrid Strategies

Some applications benefit from combining upfront retrieval for speed with autonomous exploration capabilities. Claude Code exemplifies this approach by preloading CLAUDE.md files while using tools like grep to dynamically fetch additional files.

## Managing Extended Interactions

Three techniques address context limitations for long-horizon tasks:

### Compaction

This involves summarizing conversation history and reinitializing with compressed context. Implementation requires balancing recall (capturing all relevant information) with precision (eliminating superfluous details). Tool result clearing represents a lightweight form where the agent no longer needs raw tool outputs appearing repeatedly in history.

### Structured Note-Taking

Agents maintain external memory files (like NOTES.md or to-do lists) persisted outside the context window, accessible during future interactions. This enables long-running tasks to maintain state across context resets. The Pokémon-playing Claude agent demonstrates this principle, tracking game progress across thousands of steps without losing strategic information.

### Sub-Agent Architectures

Specialized sub-agents handle focused tasks and return condensed summaries (typically 1,000-2,000 tokens) to a coordinating main agent. This separation of concerns isolates detailed exploration contexts from the primary decision-making loop, improving overall coherence on complex research and analysis tasks.

## Core Principle

Throughout all techniques, the guiding principle remains consistent: discover "the smallest set of high-signal tokens that maximize the likelihood of your desired outcome." As models become more capable, they require "less prescriptive engineering, allowing agents to operate with more autonomy," yet "treating context as a precious, finite resource will remain central to building reliable, effective agents."
