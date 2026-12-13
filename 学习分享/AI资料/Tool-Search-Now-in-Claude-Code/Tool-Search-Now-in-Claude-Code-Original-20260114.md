---
title: "Tool Search now in Claude Code"
author: Thariq (@trq212)
date: 2026-01-14
source: https://x.com/trq212/status/2011523109871108570
company: other
tags:
  - AI学习
  - claude-code
  - MCP
---

> [!info] Source
> Original article by [Thariq (@trq212)](https://x.com/trq212) on X, published 2026-01-14.

# Tool Search now in Claude Code

Today we're rolling out MCP Tool Search for Claude Code. As MCP has grown to become a more popular protocol and agents have become more capable, we've found that MCP servers may have up to 50+ tools and take up a large amount of context.

Tool Search allows Claude Code to dynamically load tools into context when MCP tools would otherwise take up a lot of context.

## How it works

- Claude Code detects when your MCP tool descriptions would use more than 10% of context
- When triggered, tools are loaded via search instead of preloaded
- Otherwise, MCP tools work exactly as before.

This resolves one of our most-requested features on GitHub: lazy loading for MCP servers. Users were documenting setups with 7+ servers consuming 67k+ tokens.

## If you're making a MCP server

Things are mostly the same, but the "server instructions" field becomes more useful with tool search enabled. It helps Claude know when to search for your tools, similar to skills.

## If you're making a MCP client

We highly suggest implementing the ToolSearchTool, you can find the docs here. We implemented it with a custom search function to make it work for Claude Code.

## What about programmatic tool calling?

We experimented with doing programmatic tool calling such that MCP tools could be composed with each other via code. While we will continue to explore this in the future, we felt the most important need was to get Tool Search out to reduce context usage.

Tell us what you think here or on Github as you see the ToolSearchTool work.
