---
title: "How AI Assistance Impacts the Formation of Coding Skills"
date: 2026-01-29
source: https://www.anthropic.com/research/AI-assistance-coding-skills
company: anthropic
tags:
  - AI学习
---

# How AI Assistance Impacts the Formation of Coding Skills

> [!info] 文章信息
> - **来源：** [Anthropic Research](https://www.anthropic.com/research/AI-assistance-coding-skills)
> - **发布日期：** 2026-01-29
> - **论文：** [arxiv.org/abs/2601.20245](https://arxiv.org/abs/2601.20245)

---

## Introduction

Research demonstrates that AI assists people in completing job tasks more quickly. An observational study of Claude.ai data found AI can accelerate some tasks by 80%. However, this productivity gain raises questions: when people use AI assistance, they become less engaged with work and reduce effort -- essentially offloading thinking to AI.

It remains unclear whether cognitive offloading prevents skill development or -- in coding specifically -- understanding the systems being built. This randomized controlled trial with software developers investigates potential downsides of workplace AI use.

The question carries broad implications for AI product design, workplace policies, and societal resilience. Coding exemplifies the tension: as automation increases work speed, humans still need skills to catch errors, guide output, and oversee AI in high-stakes environments. Does AI provide shortcuts to both skill development and efficiency, or do productivity gains undermine skill development?

## Study Overview

Researchers examined: 1) how quickly software developers acquired new skills with and without AI assistance, and 2) whether AI use reduced code comprehension.

**Key Finding:** AI assistance caused statistically significant mastery decreases. Quiz participants using AI scored 17% lower than hand-coders -- nearly two letter grades. AI slightly accelerated task completion without reaching statistical significance.

Importantly, AI use didn't guarantee lower scores. How participants used AI influenced information retention. Those showing stronger mastery used AI to build comprehension through follow-up questions, explanations, and independent conceptual exploration.

## Study Design

Researchers recruited 52 mostly junior software engineers with weekly Python experience for over one year. Participants had some AI coding familiarity but were unfamiliar with Trio, the Python library used.

The study comprised three parts: warm-up; main task coding two features using Trio (requiring asynchronous programming knowledge); and assessment. Participants were told quizzes would follow but encouraged working quickly.

The coding task mimicked self-guided tool learning. Participants received problem descriptions, starter code, and Trio concept explanations. An online platform featured an AI sidebar assistant with code access capable of generating correct solutions upon request.

## Evaluation Design

Assessment drew from computer science education research identifying four mastery question types:

**Debugging:** Identifying and diagnosing code errors -- crucial for detecting AI-generated code incorrectness and understanding failures.

**Code Reading:** Comprehending code function -- enabling verification of AI-written code before deployment.

**Code Writing:** Writing or selecting correct coding approaches -- where low-level syntax becomes less important with further AI integration than high-level system design.

**Conceptual:** Understanding core tool and library principles -- critical for assessing whether AI-generated code employs appropriate design patterns adhering to library intent.

Assessment emphasized debugging, code reading, and conceptual problems as most important for overseeing increasingly AI-generated code.

## Results

AI group participants finished approximately two minutes faster, though not statistically significantly. However, test score differences were significant: AI groups averaged 50% versus 67% in hand-coding groups -- nearly two letter grades (Cohen's d=0.738, p=0.01). The largest score gap appeared in debugging questions, suggesting particular concern about understanding code incorrectness when AI impedes development.

## Qualitative Analysis: AI Interaction Modes

Researchers manually annotated screen recordings examining query composition time, question types, errors, and active coding duration.

Surprisingly, participants spent considerable time with AI assistants -- some taking 11 minutes (30% of allotted time) composing up to 15 queries. This explained modest average speedup despite non-significant productivity improvement. AI likely produces greater productivity gains on repetitive or familiar tasks.

Unsurprisingly, no-AI participants encountered more errors -- syntax and Trio concept errors mapping directly to assessment topics. Researchers hypothesize control group participants improved debugging skills through independent error resolution.

Researchers grouped participants by AI interaction patterns, identifying distinct completion time and learning outcomes.

### Low-Scoring Patterns

Low-scoring patterns averaged under 40%, showing heavy AI reliance with less independent thinking and more cognitive offloading:

- **AI Delegation** (n=4): Wholly relying on AI for code writing and task completion. Fastest completion with few or no errors.
- **Progressive AI Reliance** (n=4): Starting with one or two questions, eventually delegating all code writing. Poor quiz performance from not mastering second-task concepts.
- **Iterative AI Debugging** (n=4): Relying on AI for debugging and verification. More questions asked but problem-solving delegation rather than comprehension clarification. Poor scores and slower task completion.

### High-Scoring Patterns

High-scoring patterns averaged 65% or higher:

- **Generation-then-Comprehension** (n=2): Generating code, then manually copying and pasting it, followed by follow-up questions improving understanding. Not particularly fast but showing higher understanding.
- **Hybrid Code-Explanation** (n=3): Composing hybrid queries requesting code generation with explanations. More time required but supporting comprehension.
- **Conceptual Inquiry** (n=7): Asking only conceptual questions, relying on improved understanding for task completion. Many errors encountered but independently resolved. Fastest among high-scoring patterns, second fastest overall.

Qualitative analysis doesn't establish causal interaction-pattern-to-learning links but identifies associated behaviors with different outcomes.

## Conclusion

Results suggest aggressive workplace AI incorporation -- particularly in software engineering -- involves trade-offs. Not all AI-reliance is equivalent: interaction methods while pursuing efficiency affect learning amounts. Under time and organizational pressures, junior developers may prioritize speed over skill development -- notably compromising debugging abilities.

These preliminary results suggest significant company considerations when transitioning toward greater AI-to-human-code ratios. Productivity benefits may cost validation skills when junior engineers' development has been stunted. Managers should intentionally deploy AI tools at scale with systems ensuring continued engineer learning and meaningful system oversight.

For novice workers, this study evidences intentional AI-tool skill development value. Cognitive effort -- even painful struggle -- likely matters for mastery. This applies to individual AI-work choices and tool selection. Major LLM services provide learning modes "designed to foster understanding." Understanding AI-learning impacts can guide design; "AI assistance should enable humans to work more efficiently and develop new skills at the same time."

Prior studies show mixed AI-productivity effects. Prior Anthropic research found AI reduces some task time by 80% -- seemingly conflicting with presented findings. Both studies ask different questions using different methods: earlier observational work measured productivity on familiar-skill tasks while this examines new-skill learning. AI may simultaneously accelerate practiced-skill productivity and hinder new-skill acquisition, requiring further research.

This study represents initial human-AI collaboration worker-experience inquiry. The relatively small sample assessed comprehension shortly after coding. Whether immediate quiz performance predicts longer-term development remains unresolved. Future studies should investigate AI effects beyond coding, longitudinal effect dissipation, and AI-versus-human-assistance differences.

Ultimately, accommodating skill development amid AI requires expansive worker-impact views. AI-augmented workplaces benefit from productivity gains, but also from expertise development enabling those gains.

## Acknowledgments

Judy Hanwen Shen and Alex Tamkin led this project. Jake Eaton, Stuart Ritchie, and Sarah Pollack provided editorial support.

Ethan Perez, Miranda Zhang, and Henry Sleight enabled the project through the Anthropic Safety Fellows Program. Matthew Jorke, Juliette Woodrow, Sarah Wu, Elizabeth Childs, Roshni Sahoo, Nate Rush, Julian Michael, and Rose Wang provided experimental design feedback.

---

## Related Documents

- 论文: [arxiv.org/abs/2601.20245](https://arxiv.org/abs/2601.20245)

---
