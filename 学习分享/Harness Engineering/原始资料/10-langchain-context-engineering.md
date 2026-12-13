---
title: "Context Engineering for Agents"
source: https://blog.langchain.com/context-engineering-for-agents/
author: LangChain
date: 2025
category: best-practice
---

# Context Engineering for Agents

## Core Concept

Context engineering represents the strategic practice of optimizing what information appears in an LLM's working memory at each step. As Andrej Karpathy explains, this involves the "delicate art and science of filling the context window with just the right information for the next step."

LLMs function like operating systems where the context window serves as RAM. Just as systems manage limited memory capacity, developers must curate which information fits within token constraints.

## Four Primary Strategies

### 1. Write Context
Saving information outside the context window for later agent access.
- **Scratchpads:** Agents document reasoning and plans through tool calls or state fields
- **Memories:** Systems capture insights across multiple sessions (e.g., ChatGPT, Cursor auto-generate long-term memories)

### 2. Select Context
Retrieving relevant information into the context window when needed.
- Accessing scratchpad contents via tool calls
- Retrieving episodic / procedural / semantic memories
- Using embeddings and knowledge graphs
- Applying RAG to tool descriptions (up to 3x accuracy improvement)

### 3. Compress Context
Maintaining only essential tokens required for task completion.
- **Summarization:** Claude Code implements "auto-compact" after reaching 95% context capacity
- **Trimming:** Removing older messages or applying trained pruners like Provence

### 4. Isolate Context
Distributing information across separate contexts to prevent overload.
- **Multi-agent systems:** Dedicated tools and isolated context windows
- **Sandboxed environments:** External state storage
- **State schemas:** Runtime objects isolate information from LLM access until necessary

## Critical Challenges

Long-running agents face:
- **Context poisoning:** Hallucinations contaminating stored information
- **Context distraction:** Excessive content overwhelming model focus
- **Context confusion:** Irrelevant material influencing responses
- **Context clash:** Contradictory information within the same context

## Key Takeaway

Context engineering emerges as the foundational engineering discipline for building effective agents.
