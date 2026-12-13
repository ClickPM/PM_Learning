---
title: "Building Effective Agents"
source: https://www.anthropic.com/research/building-effective-agents
author: "Erik Schluntz, Barry Zhang"
date: 2024-12-19
---

# Building Effective Agents

**Published:** December 19, 2024
**Authors:** Erik Schluntz and Barry Zhang

## Overview

Anthropic shares insights from working with dozens of teams building LLM agents. The key finding: "the most successful implementations use simple, composable patterns rather than complex frameworks."

## Key Definitions

**Agentic systems** encompass both workflows and agents:
- **Workflows**: LLMs and tools orchestrated through predefined code paths
- **Agents**: Systems where LLMs dynamically direct their own processes and tool usage

## When to Build Agents

The guidance emphasizes starting simple. Agentic systems trade latency and cost for better task performance—only justified when simpler solutions fall short. For many applications, optimizing single LLM calls with retrieval and contextual examples suffices.

## Recommended Frameworks

- Claude Agent SDK
- Strands Agents SDK by AWS
- Rivet (drag-and-drop GUI builder)
- Vellum (GUI tool for workflows)

**Important caveat**: "developers start by using LLM APIs directly: many patterns can be implemented in a few lines of code."

## Core Patterns

### Building Block: Augmented LLM

Enhanced with retrieval, tools, and memory capabilities. Developers should focus on tailoring these to specific use cases and providing clear interfaces.

### Workflows

#### Prompt Chaining

Decomposes tasks into sequential steps with programmatic checks. Ideal for fixed subtasks where accuracy matters more than speed.

#### Routing

Classifies inputs and directs them to specialized handlers, improving performance across diverse input types.

#### Parallelization

Runs LLM calls simultaneously either through sectioning (independent subtasks) or voting (multiple perspectives). Effective when divisions enable speed or multiple attempts increase confidence.

#### Orchestrator-Workers

A central LLM dynamically breaks down tasks and delegates to workers. Suited for unpredictable subtask requirements, like complex coding changes.

#### Evaluator-Optimizer

One LLM generates responses while another provides iterative feedback. Works best with clear evaluation criteria.

### Agents

Autonomous systems that plan and operate independently after receiving initial direction. They require "ground truth" from environmental feedback at each step and benefit from stopping conditions and human checkpoints.

Best applied to open-ended problems where step counts cannot be predicted. Examples include resolving SWE-bench coding tasks and computer use scenarios.

## Three Core Implementation Principles

1. Maintain **simplicity** in agent design
2. Prioritize **transparency** by showing planning steps explicitly
3. Craft agent-computer interfaces through thorough **documentation and testing**

## Tool Engineering

Tool design deserves equal attention to overall prompts. Key recommendations:

- Provide adequate tokens for model reasoning
- Keep formats aligned with naturally-occurring internet text
- Eliminate formatting overhead (avoid complex line counting)
- Include example usage and edge cases
- Test extensively in workbenches
- Apply "poka-yoke" principles to prevent mistakes

The SWE-bench coding agent required more optimization time on tools than on overall prompting. One example: switching to absolute filepaths eliminated relative path errors entirely.

## Real-World Applications

### Customer Support

Combines chatbot interfaces with tool integration for data retrieval, actions (refunds, tickets), and success measurement.

### Coding Agents

Provide verifiable outputs through automated tests, enable iterative improvement, and measure quality objectively. Teams now solve real GitHub issues via SWE-bench Verified benchmarks.

## Key Takeaway

Success depends on building the right system for specific needs, not the most sophisticated one. Start simple, measure performance, and add complexity only when proven beneficial.
