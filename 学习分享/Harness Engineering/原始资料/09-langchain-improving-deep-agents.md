---
title: "Improving Deep Agents with Harness Engineering"
source: https://blog.langchain.com/improving-deep-agents-with-harness-engineering/
author: LangChain
date: 2026-03
category: case-study
---

# Improving Deep Agents with Harness Engineering

## Key Result

LangChain's coding agent jumped from **position 30 to position 5** on Terminal Bench 2.0, improving **13.7 points** (52.8% → 66.5%) — by optimizing only the harness, not the model.

## What is Harness Engineering?

"The goal of a harness is to mold the inherently spiky intelligence of a model for tasks we care about."

The approach involves building systems and tooling around models to optimize outcomes like task performance, token efficiency, and latency.

## Three Primary Optimization Areas

1. System prompts
2. Tools available to agents
3. Middleware (hooks around model and tool calls)

## Major Enhancements

### Build & Self-Verification Loop
Agents frequently stopped after writing code without testing. The team implemented a structured four-phase approach:
1. **Planning & Discovery**
2. **Build**
3. **Verify**
4. **Fix**

A `PreCompletionChecklistMiddleware` forces verification before task completion.

### Environmental Context
`LocalContextMiddleware` maps the working environment automatically, injecting directory structures, available tools, and time budgets.

### Pattern Detection
`LoopDetectionMiddleware` tracks file edits and intervenes when agents repeat failing approaches excessively.

### Reasoning Budget Allocation
"Reasoning sandwich" strategy — greater resources to planning and verification, standard reasoning for implementation.

## Trace Analysis Strategy

An automated Agent Skill analyzes error patterns across experimental runs, generating targeted improvement suggestions — similar to machine learning boosting techniques.

## Key Principles for Agent Design

1. Assemble context on behalf of agents to reduce environmental search errors
2. Aggressively prompt agents to verify work through testing
3. Use execution traces as feedback signals for debugging
4. Design guardrails addressing current model limitations
5. Tailor harnesses to specific model architectures and their unique capabilities
