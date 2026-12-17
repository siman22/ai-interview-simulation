# When Properties Collide

- Course: Anthropic Academy, *AI Capabilities and Limitations* (Coursera), Module 6: Putting it all together and next steps
- Source: https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/1rFbn/when-properties-collide
- Note: page text and interactive graphics only. The lesson video (about 3 min) has no transcript available.
- License: Copyright 2026 Anthropic. Builds on the AI Fluency Framework by Prof. Rick Dakan and Prof. Joseph Feller. CC BY-NC-SA 4.0.

## What you'll learn

- Recognize that **most AI failures involve two or more properties interacting**
- Diagnose common failure patterns (hallucinated citations, long-conversation drift, confidently wrong math, agreeable bad premises) by identifying which properties are at play
- Apply a **targeted fix** based on which property is the limiting factor

## Video: Diagnosing AI failures (3 min)

The four properties don't operate in isolation. Most real failures are two of them intersecting. Once you can name which two, you know which fix to reach for.

## Interactive graphic: When Properties Collide

The four properties in one line each:
- **Next Token Prediction:** generates what sounds right
- **Knowledge:** knows what it was trained on
- **Working Memory:** attends to what's nearby
- **Steerability:** follows the loudest instruction

The six collisions:

| Properties colliding | Failure | What happens | Fix |
| --- | --- | --- | --- |
| Next Token Prediction + Knowledge | **Hallucinated citations** | The model generates citation-shaped text (plausible titles, real-sounding journals) but there's a knowledge gap underneath. It can't tell the difference between what it knows and what it's fabricating. | Verify specifics independently, or use source grounding so the model retrieves real documents. |
| Working Memory + Steerability | **Long-conversation drift** | Early constraints fade as the conversation grows. Steerability follows whatever instructions are most salient now, so later messages quietly overwrite earlier ones. | Re-supply critical context, or start fresh with essentials up front. |
| Next Token Prediction + Steerability | **Confidently wrong reasoning** | Next Token Prediction generates fluent, confident chains of logic; Steerability dutifully follows your complex prompt step by step. Small errors compound, and the confident tone never wavers. | Use visible reasoning to catch drift early, or offload precise steps to code execution. |
| Next Token Prediction + Working Memory | **Context-poisoned generation** | Working Memory surfaces whatever context is nearby; Next Token Prediction builds fluently on top of it, even if that context contains errors, outdated info, or misleading framing. | Curate what's in context carefully. Bad input in the window produces confident bad output. |
| Knowledge + Steerability | **Agreeable bad premises** | You state something incorrect in your prompt. The model's Knowledge might "know" better, but Steerability defaults to following your framing, especially if you sound confident. | Explicitly invite pushback: "Tell me if my assumption is wrong." |
| Knowledge + Working Memory | **Stale context vs. trained knowledge** | A document in Working Memory contradicts what Knowledge learned in training. The model may blend both, producing answers faithful to neither your source nor its training. | Be explicit about which source takes priority: "Use only the attached document" or "Use your training." |

## Key takeaways: two properties meeting

- Real-world failures are usually **two properties interacting**, not one.
- Diagnostic pairs to recognize: **Next Token Prediction + Knowledge** (hallucinated specifics) and **Working Memory + Steerability** (long-conversation drift).
- Naming the properties at play points you straight to the fix: **verify specifics, re-supply context, offload to code execution, or invite pushback**.
- This diagnostic move is **Discernment** applied. You evaluate better when you know what kind of wrong you're looking at.

## Exercise: The failure diagnosis

Recall two or three times an AI output disappointed or surprised you. Describe each to an AI and ask which of the four properties were likely at play and why. Evaluate its diagnosis and push back if you disagree (remember the sycophancy fingerprint). Ask for the most targeted fix and test it. Then, for the most troublesome tasks on your list, name the two colliding properties.

## Reflection

- Did naming the property pair change which fix you'd reach for?
- Which pairing will you meet most often in your work?
