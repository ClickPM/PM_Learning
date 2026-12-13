---
title: "Harness Engineering"
source: https://martinfowler.com/articles/exploring-gen-ai/harness-engineering.html
author: Birgitta Böckeler (Thoughtworks)
date: 2026-02-17
category: core-concept
---

# Harness Engineering

**Author:** Birgitta Böckeler, Distinguished Engineer at Thoughtworks

**Date:** February 17, 2026

## Core Concept

The article examines OpenAI's approach to maintaining large AI-generated codebases using "harness engineering"—a framework combining deterministic tools and LLM-based agents to maintain code quality and architectural integrity without manual coding.

## Key Components of the Harness

OpenAI's approach involves three main categories:

1. **Context Engineering**: Enhanced knowledge bases within codebases, plus dynamic context from observability and browser navigation
2. **Architectural Constraints**: Both LLM-based agents and deterministic linters/structural tests monitoring compliance
3. **Garbage Collection**: Periodic agents identifying documentation inconsistencies and constraint violations

As the OpenAI team notes, "When the agent struggles, we treat it as a signal: identify what is missing—tools, guardrails, documentation—and feed it back into the repository" through automated fixes.

## Key Insights

**Service Templates Evolution**: Harnesses may become standardized starting points for common application topologies, similar to contemporary service templates.

**Runtime Constraints**: Rather than unlimited flexibility, maintainable AI-generated code requires constraining the solution space through specific patterns and enforced boundaries.

**Tech Stack Convergence**: AI-driven development may push organizations toward fewer technology stacks optimized for "AI-friendliness" rather than developer preference.

**Legacy Code Challenge**: Retrofitting harnesses onto existing non-standardized codebases may prove impractical.

## Critical Gap

The article notably lacks verification of actual functionality and behavioral correctness—focusing instead on code quality and maintainability metrics.
