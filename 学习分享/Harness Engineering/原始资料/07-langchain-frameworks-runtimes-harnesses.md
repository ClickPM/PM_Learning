---
title: "Agent Frameworks, Runtimes, and Harnesses"
source: https://blog.langchain.com/agent-frameworks-runtimes-and-harnesses-oh-my/
author: LangChain
date: 2026-03
category: framework
---

# Agent Frameworks vs Runtimes vs Harnesses: A Taxonomy

## Overview

The article presents a framework for categorizing three distinct types of AI/agent development tools maintained by LangChain: agent frameworks, agent runtimes, and agent harnesses.

## Agent Frameworks (LangChain)

Agent frameworks provide core abstractions that establish mental models for building applications. "Abstractions should ideally make it easier to get started" while providing standardized approaches that help developers transition between projects.

LangChain exemplifies this category. During version 1.0 development, the team focused heavily on designing abstractions for structured content, agent loops, and middleware.

Other examples: Vercel's AI SDK, CrewAI, OpenAI Agents SDK, Google ADK, LlamaIndex.

## Agent Runtimes (LangGraph)

Runtimes address production-level infrastructure needs:
- Durable execution
- Streaming support
- Human-in-the-loop capabilities
- Thread-level persistence
- Cross-thread data management

LangGraph was built as "a production ready agent runtime from scratch." Comparable: Temporal, Inngest.

"LangChain 1.0 is built on top of LangGraph to take advantage of the agent runtime it provides."

## Agent Harnesses (DeepAgents)

Operating at a higher abstraction level than frameworks, harnesses come "with batteries included"—featuring:
- Default prompts
- Opinionated tool handling
- Planning capabilities
- Filesystem access

DeepAgents functions as a general-purpose equivalent to Claude Code. Few alternatives currently exist, though coding CLIs might qualify.

## Application Matrix

Select the appropriate tool based on project requirements, though there is ongoing conceptual overlap and definitional murkiness across all three categories.
