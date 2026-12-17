# Steerability

- Course: Anthropic Academy, *AI Capabilities and Limitations* (Coursera), Module 5: Steerability
- Source: https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/RF2HH/steerability
- Note: page text and interactive graphics only. The lesson video (about 5 min) has no transcript available.
- License: Copyright 2026 Anthropic. Builds on the AI Fluency Framework by Prof. Rick Dakan and Prof. Joseph Feller. CC BY-NC-SA 4.0.

## What you'll learn

- Explain **why steerability works** (fine-tuning taught the model instruction-following) and **why it has limits** (instructions are followed via **pattern-matching, not understanding**)
- Predict where control is tightest (**short, concrete, verifiable instructions**) versus loosest (**long reasoning chains, abstract asks, native precision tasks**)
- Identify **reasoning drift, letter-over-spirit, and brittle arithmetic** as characteristic steerability failures
- Recognize **system prompts, code execution, visible reasoning, and structured outputs** as product features addressing this limitation

## Video: How steerability affects generative AI outputs (5 min)

The model follows your instructions the same way it does everything else: by **continuing a pattern**. That makes it remarkably steerable. It also means there's always a **gap between what you intended and what landed**, and most of the interesting failures live in that gap.

## Interactive activity: Steerability

**Question: How much am I in control?**

*Before you read:* "You ask AI to write exactly 100 words, no more. How closely do you need to check the result?" The typical placement is **Spot-check**: format and length instructions are exactly what fine-tuning optimized for. The model follows them closely, though exact counts can drift by a word or two.

- **Capability end:** short, concrete, verifiable instructions ("respond as a table", "under 100 words").
- **Limitation end:** long reasoning chains, abstract asks, native precision.

**What this enables**
- Precise control over format, style, length, and tone
- **Role-setting:** adopt a persona or expertise framing and hold it
- Multi-step task execution following a clear process
- Iterative refinement ("make it shorter", "more specific here")

**Where it characteristically fails**
- **Reasoning drift:** small errors compound over long chains
- **Letter over spirit:** instruction satisfied literally, intent missed
- **Prompt injection:** unwanted/unsafe instructions in documents can be followed too

**Product features that push the edge out**
- **System prompts / custom instructions:** standing directions that don't dilute
- **Code execution:** offload math to an actual interpreter
- **Visible reasoning:** catch drift at step two, not the final answer
- **Structured output modes:** cut down on letter-over-spirit wandering

## Key takeaways: how much are you actually in control?

- **Steerability means the model follows instructions via Next Token Prediction.**
- **Capability zone:** short, concrete, verifiable instructions: format specs, length limits, explicit roles.
- **Limitation zone:** long chains of reasoning, abstract or ambiguous instructions, anything requiring native numerical or logical precision.
- **Characteristic failures:** **reasoning drift** (small errors compound) and **letter-over-spirit** (the instruction was honoured but the intent wasn't).
- System prompts, code execution, visible reasoning, and structured output modes exist to keep your intent from diluting.
- When an instruction is followed literally but uselessly, **restate the goal**. Repeating the instruction with more force won't close the gap.
- **4D connection:** Steerability is what makes **Description** powerful and what bounds it. Understanding the gap between words and intent changes how you write prompts and where you insert **checkpoints**.

## Exercise: The goal rewrite

Write your task's goal in one sentence ("Convince my team this timeline is realistic" is a goal; "three bullet points" is a format).

1. **Tight control:** give a short, concrete, verifiable instruction (three-column table, exactly five bullets) and check whether it held precisely.
2. **Reasoning drift:** ask for a version needing 4–5 dependent steps. Did an early error carry through? Retry, asking it to stop and show step 2 before continuing. Compare with and without the checkpoint.
3. **Letter vs. spirit:** give an instruction that can be satisfied literally but uselessly ("make this shorter" when the problem is structure). Then re-prompt with the goal stated alongside the instruction and compare.

## Reflection

- How often do you state format but not goal? What changes when you include both?
- Where will you add a mid-process checkpoint?
