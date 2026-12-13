---
title: "Introducing Advanced Tool Use on the Claude Developer Platform"
source: https://www.anthropic.com/engineering/advanced-tool-use
author: Anthropic
date: 2025-11-24
---

# Introducing Advanced Tool Use on the Claude Developer Platform

**Published:** November 24, 2025

## Overview

Anthropic has released three beta features enabling Claude to work more efficiently with extensive tool libraries: Tool Search Tool, Programmatic Tool Calling, and Tool Use Examples.

## The Three Features

### Tool Search Tool

This feature allows dynamic tool discovery rather than loading all definitions upfront. According to the article, "Claude only sees the tools it actually needs for the current task." The Tool Search Tool reduces token consumption by 85% while maintaining access to complete tool libraries. Testing showed Opus 4 improved from 49% to 74% accuracy, and Opus 4.5 from 79.5% to 88.1%.

**Implementation approach:**
- Mark tools with `defer_loading: true` for on-demand discovery
- Load only 3-5 relevant tools (~3K tokens) versus all definitions (~72K tokens)
- Preserve prompt caching by excluding deferred tools from initial prompts

**Best for:** Systems with 10+ tools consuming over 10K tokens, especially MCP-powered architectures with multiple servers.

### Programmatic Tool Calling

This enables Claude to orchestrate tools through Python code rather than sequential API calls, preventing intermediate results from consuming context. The approach processes tool outputs within a sandboxed environment, returning only final results to Claude.

**Key benefits:**
- Token consumption dropped from 43,588 to 27,297 (37% reduction)
- Eliminates 19+ inference passes when orchestrating 20+ tool calls
- Internal knowledge retrieval improved from 25.6% to 28.5%

**Example use case:** Budget compliance checking across multiple team members processes thousands of expense line items without flooding Claude's context window.

**Best for:** Multi-step workflows, large dataset processing, parallel operations across many items.

### Tool Use Examples

This feature provides concrete usage patterns beyond JSON Schema constraints. Rather than relying solely on schema definitions, developers can demonstrate how optional parameters, nested structures, and API conventions should be used.

**Impact:** Accuracy improved from 72% to 90% on complex parameter handling in internal testing.

**Best for:** Complex nested structures, tools with many optional parameters, domain-specific API conventions.

## Implementation Guidance

- **Layer strategically:** Address the biggest bottleneck first (context bloat, intermediate results, or parameter errors)
- **Set clear descriptions:** Tool search effectiveness depends on clear, descriptive names and documentation
- **Keep high-use tools always loaded:** Balance immediate access with on-demand discovery for remaining tools
- **Document return formats:** Help Claude write correct parsing logic for programmatic execution

## Getting Started

Enable the beta with the header `"advanced-tool-use-2025-11-20"` and include the relevant tools in your configuration. Detailed documentation and cookbooks are available through the Claude Developer Platform.

---

## Related Documents

- [[25-anthropic-advanced-tool-use|Anthropic - Advanced Tool Use]]
- Source: https://www.anthropic.com/engineering/advanced-tool-use

---
