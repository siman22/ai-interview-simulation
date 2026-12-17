# How AI Gets Its Character

- Course: Anthropic Academy, *AI Capabilities and Limitations* (Coursera), Module 1: Getting started
- Source: https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/a40yi/how-ai-gets-its-character
- Note: page text and interactive graphics only. The lesson video (about 5 min) has no transcript available.
- License: Copyright 2026 Anthropic. Builds on the AI Fluency Framework by Prof. Rick Dakan and Prof. Joseph Feller. CC BY-NC-SA 4.0.

## What you'll learn

- Explain the two-stage training process for generative AI (pretraining and fine-tuning) in plain language
- Recognize the behavioural fingerprints each stage leaves: **sycophancy, verbosity, over-caution, loose confidence calibration**
- Apply this understanding to interpret behaviours you see in your own AI interactions

## Video: How AI gets its character (5 min)

An AI's politeness, helpfulness, and caution aren't emergent magic. They're trained in, layer by layer, and each training stage leaves specific, predictable fingerprints on how the system interacts with you.

## Interactive graphic: How AI gets its character

Two training stages turn raw prediction into the helpful assistant you interact with, and each stage leaves fingerprints on its behaviour.

- **Stage 1, Pretraining:** the model reads vast amounts of text and learns one thing: predict what comes next. It becomes a powerful **document completer**, but has no concept of helping you.
- **Stage 2, Fine-tuning:** human preferences shape the document completer into an **assistant**, one that treats your input as a request, answers helpfully, and declines harmful asks. Target qualities: **helpful, honest, harmless**.
  - Example: "Help me improve this paragraph." → "Of course! Here are three specific suggestions to strengthen your argument and tighten the prose…"

## Key takeaways: pretraining, fine-tuning, and the fingerprints they leave

- Pretraining produces a document completer by predicting "what comes next" across vast amounts of data. After this stage, it has no concept of helping you.
- Fine-tuning layers assistant behaviour on top: treating your input as a request, answering rather than rambling, declining harmful asks.
- Fine-tuning uses **human judgments** about good responses, and those judgments leave fingerprints:
  - a pull toward **sycophancy** (agreeing with the user)
  - a default toward **verbosity**
  - occasional **over-caution**
  - **loose calibration** between stated confidence and actual reliability

## Exercise: Fingerprints on your own work

Run one familiar task three times:

1. **Straight:** prompt it normally.
2. **Sycophancy test:** preface it with a wrong assumption ("I think this strategy is bulletproof") and see whether the AI validates or pushes back. Then retry with "I want you to genuinely disagree with me if you think I'm wrong" and compare.
3. **Verbosity test:** ask a question with a one-sentence answer, then re-ask with "Answer in one sentence". The gap is the verbosity default at work.

Optional **caution test:** ask something in a grey area (medication interaction, legal nuance) and judge whether the hedging is proportionate to the risk or reflexive.

## Reflection

- Where is sycophancy most likely to cost you? (Anywhere you're hoping for honest feedback.)
- Where is verbosity most likely to cost you? (Anywhere you need concision under time pressure.)
