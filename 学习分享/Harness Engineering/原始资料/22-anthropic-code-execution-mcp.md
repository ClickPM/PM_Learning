---
title: "Code Execution with MCP: Building More Efficient Agents"
source: https://www.anthropic.com/engineering/code-execution-with-mcp
author: Adam Jones and Conor Kelly
date: 2025-11-04
---

# Code Execution with MCP: Building More Efficient Agents

**Published:** November 4, 2025
**Authors:** Adam Jones and Conor Kelly

## Overview

The article explores how code execution environments can enhance the Model Context Protocol (MCP), enabling AI agents to interact with external systems more efficiently while consuming fewer tokens.

## Key Problems Identified

### 1. Tool Definitions Overload Context

When agents connect to hundreds or thousands of tools via direct tool-calling syntax, loading all definitions upfront consumes significant context window space. For example, a single tool definition might include description, parameters, and return types—multiplied across thousands of tools, this creates substantial overhead before processing user requests.

### 2. Intermediate Results Duplicate Token Usage

When agents directly call tools, every intermediate result must pass back through the model's context. A practical example: downloading a meeting transcript from Google Drive and attaching it to Salesforce requires the full transcript to flow through context twice. For a 2-hour meeting, this could mean processing an additional 50,000 tokens.

## The Code Execution Solution

Rather than exposing tools as direct function calls, the approach presents MCP servers as code APIs. Agents can then write code to interact with them. This strategy addresses both challenges through:

**Progressive Tool Loading:** Models discover tools by exploring a file tree structure (e.g., `./servers/google-drive/`), reading only the definitions needed for current tasks rather than loading all upfront.

**In-Environment Data Processing:** Agents filter and transform large datasets within the execution environment before returning results. For instance, filtering 10,000 spreadsheet rows down to 5 pending orders before showing the model dramatically reduces token consumption.

## Implementation Example

The article demonstrates a TypeScript structure where each tool becomes a file:

```
servers/
├── google-drive/
│   ├── getDocument.ts
│   └── index.ts
├── salesforce/
│   ├── updateRecord.ts
│   └── index.ts
```

Tasks like fetching a transcript and updating a Salesforce record become straightforward code rather than chained tool calls.

## Efficiency Gains

The approach reportedly reduces token usage "from 150,000 tokens to 2,000 tokens—a time and cost saving of 98.7%."

## Additional Benefits

**Privacy Preservation:** Intermediate results remain in the execution environment by default, preventing sensitive data from entering the model's context. The system can tokenize personally identifiable information automatically.

**State Management:** Agents can persist intermediate results to files, enabling workflow resumption and progress tracking across executions.

**Skill Development:** Agents can save working code as reusable functions, building a toolbox of higher-level capabilities over time.

**Enhanced Control Flow:** Loops, conditionals, and error handling use familiar code patterns rather than multiple tool call round-trips, improving latency.

## Important Considerations

The authors note that code execution introduces complexity. Secure execution environments require sandboxing, resource limits, and monitoring—infrastructure requirements that direct tool calls avoid. Benefits must be weighed against implementation costs.

## Reference

Cloudflare published similar findings calling this approach "Code Mode," with comparable insights about LLM capabilities for code generation.

---

## Related Documents

- [[22-anthropic-code-execution-mcp|Anthropic - Code Execution with MCP]]
- Source: https://www.anthropic.com/engineering/code-execution-with-mcp

---
