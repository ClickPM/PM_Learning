---
title: "Measuring AI Agent Autonomy in Practice"
date: 2026-02-18
source: https://www.anthropic.com/research/measuring-agent-autonomy
company: anthropic
tags:
  - AI学习
  - agent
---

# Measuring AI Agent Autonomy in Practice

> [!info] 文章信息
> - **来源：** [Anthropic Research](https://www.anthropic.com/research/measuring-agent-autonomy)
> - **发布日期：** 2026-02-18

---

## Overview

Anthropic researchers analyzed millions of human-agent interactions across Claude Code and their public API to understand how AI agents are being deployed in real-world settings. The study examines autonomy levels, user experience patterns, operational domains, and risk profiles of AI agents in production environments.

## Key Findings

### Claude Code Operating Independently Longer

The research reveals that "the 99.9th percentile turn duration nearly doubled, from under 25 minutes to over 45 minutes" between October 2025 and January 2026. This steady increase across model releases suggests users are granting more autonomy rather than capability improvements alone driving the change.

### User Experience and Oversight Patterns

As users gain experience with Claude Code, their supervision strategies shift fundamentally. New users approve approximately 20% of actions automatically, increasing to over 40% among experienced users. Counterintuitively, interrupt rates also increase with experience -- from 5% for new users to 9% for experienced ones -- indicating a shift from action-by-action approval to strategic intervention.

### Agent Self-Regulation

Claude Code demonstrates uncertainty calibration by "asking for clarification more than twice as often as humans interrupt" on complex tasks. This self-initiated oversight complements human supervision, representing an important safety mechanism in deployed systems.

### Domain Distribution and Risk Assessment

Software engineering dominates agent usage at nearly 50% of all tool calls. Emerging applications appear in healthcare, finance, and customer service, though these remain small. Approximately 80% of tool calls include safeguards, 73% involve human oversight, and only 0.8% appear irreversible.

## Methodology

The study combines two complementary data sources:

- **Public API Analysis:** Provides broad visibility across thousands of deployments but analyzes individual tool calls rather than complete sessions
- **Claude Code Data:** Enables tracking of full workflows and session-level autonomy metrics but represents a single product focused on software engineering

## Recommendations

The research suggests:

1. **Post-deployment monitoring infrastructure** is essential for understanding real-world agent behavior beyond pre-deployment evaluations
2. **Model training for uncertainty recognition** should be prioritized to enable proactive issue surfacing
3. **Product design supporting user oversight** requires visibility tools and simple intervention mechanisms
4. **Avoid prescriptive interaction patterns** that mandate specific approval workflows, as evidence shows experienced users develop effective adaptive strategies

## Limitations

The analysis reflects Anthropic data only, focuses on specific time windows (late 2025 -- early 2026), relies on Claude-generated classifications, and cannot observe post-API-call human review in customer systems. The research acknowledges that the agent landscape evolves rapidly, potentially shifting observed patterns over time.

## Conclusion

The autonomy agents exercise emerges from interaction between model capabilities, user behavior, and product design. Effective oversight requires new monitoring infrastructure and human-AI interaction paradigms that enable both parties to manage autonomy and risk collaboratively.
