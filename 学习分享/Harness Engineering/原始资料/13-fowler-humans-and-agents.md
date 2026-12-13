---
title: "Humans and Agents in Software Engineering Loops"
source: https://martinfowler.com/articles/exploring-gen-ai/humans-and-agents.html
author: Kief Morris (Thoughtworks / Martin Fowler)
date: 2026
category: best-practice
---

# Humans and Agents in Software Engineering Loops

## Core Framework: The Why and How Loops

Morris distinguishes between two interconnected feedback cycles:
- **The Why Loop**: Where humans iterate between ideas and working software — the ultimate goals
- **The How Loop**: Where intermediate artifacts (code, tests, documentation) are created and refined

The how loop contains nested levels — features, stories, and code generation — each supporting the next.

## Three Approaches

### 1. Humans Outside the Loop ("Vibe Coding")
Developers specify desired outcomes while agents handle all implementation. Creates risks: "We care about internal quality when it affects external outcomes." Clean codebases enable faster agent iteration.

### 2. Humans In the Loop
Developers manually inspect agent-generated code at each step. Creates bottlenecks: "Agents can generate code faster than humans can manually inspect it."

### 3. Humans On the Loop (Recommended)
Rather than micromanaging outputs, humans build and maintain the **"harness"** — specifications, quality checks, and workflow guidance that direct agent behavior. This aligns with **Harness Engineering**, allowing continuous improvement without becoming a bottleneck.

## The Agentic Flywheel

The most advanced approach: directing agents to analyze results and recommend harness improvements, creating **self-improving systems** that progressively enhance themselves.

## Key Insight

> The shift from "in the loop" to "on the loop" is the essence of Harness Engineering — humans design the system of constraints, agents operate within them.
