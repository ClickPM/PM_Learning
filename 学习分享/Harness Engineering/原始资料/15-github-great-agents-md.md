---
title: "How to Write Great AGENTS.md: Lessons from 2,500+ Repositories"
source: https://github.blog/ai-and-ml/github-copilot/how-to-write-a-great-agents-md-lessons-from-over-2500-repositories/
author: GitHub
date: 2025
category: instructions
---

# How to Write Great AGENTS.md Files

## Overview

GitHub's analysis of 2,500+ repositories reveals that successful `agents.md` files define specialized AI assistants rather than generic helpers. Each agent needs a specific persona, executable commands, concrete code examples, and clear operational boundaries.

## Five Critical Success Factors

### 1. Early Command Placement
Include executable commands prominently — `npm test`, `npm run build`, `pytest -v` — with specific flags rather than just tool names.

### 2. Code Examples Over Descriptions
Real code snippets demonstrating style and expectations outperform lengthy explanations of best practices.

### 3. Clear Boundaries
Define what agents should never touch: "Never commit secrets, modify vendor directories, or change production configs."

### 4. Specific Tech Stack Details
Instead of "React project," specify "React 18 with TypeScript, Vite, and Tailwind CSS" including versions and key dependencies.

### 5. Six Core Coverage Areas
Top-performing agents address: **commands, testing, project structure, code style, git workflow, and boundaries**.

## The Six Core Agent Types Worth Building

1. **@docs-agent** — Documentation generation
2. **@test-agent** — Unit/integration/edge case testing
3. **@lint-agent** — Code style and formatting
4. **@api-agent** — REST/GraphQL endpoints
5. **@dev-deploy-agent** — Builds and local deployments
6. **Domain-specific agents** — Security, performance, accessibility

## Template Structure

- **YAML Frontmatter**: Agent name + single-sentence description
- **Persona Section**: Clear role + specializations
- **Project Knowledge**: Tech stack with versions + file structure
- **Tools Section**: Executable commands with purposes
- **Standards**: Naming conventions + code style examples
- **Boundaries**: Three-tier system (Always, Ask First, Never)

## Key Principle

> "The best agent files grow through iteration, not upfront planning." Start simple, observe mistakes, add detail incrementally.
