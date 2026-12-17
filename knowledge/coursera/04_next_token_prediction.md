# Next Token Prediction

- Course: Anthropic Academy, *AI Capabilities and Limitations* (Coursera), Module 2: Next Token Prediction
- Source: https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/sywWv/next-token-prediction
- Note: page text and interactive graphics only. The lesson video (about 4 min) has no transcript available.
- License: Copyright 2026 Anthropic. Builds on the AI Fluency Framework by Prof. Rick Dakan and Prof. Joseph Feller. CC BY-NC-SA 4.0.

## What you'll learn

- Explain Next Token Prediction as the core mechanism of generative AI and why it produces both **fluency and hallucination**
- Locate tasks on the Next Token Prediction continuum (**well-worn path vs. novel territory**)
- Identify **specificity** (names, dates, citations, statistics) as the zone where fabrication concentrates
- Recognize product features (citations, uncertainty signalling, constrained generation, generator-verifier pattern) that are mitigations for this limitation

## Video: How AI models use next token prediction (4 min)

Generative AI is closer to a vastly sophisticated **autocomplete** than to a search engine. It writes answers word by word based on what tends to follow what. That single property gives you both the fluency and the hallucination.

## Interactive activity: Next Token Prediction

**Question: Where do AI answers come from?**

*Before you read:* "You ask AI to summarize a long report. How closely do you need to check the result?" The continuum runs Trust it → Spot-check → Check details → Verify carefully → High risk. The typical placement is **Spot-check**: summarizing is a well-worn pattern the model has seen millions of times, so it usually lands cleanly. Spot-check for invented specifics.

- **Capability end:** well-worn paths: summarize, reformat, explain common concepts.
- **Limitation end:** novel territory, sparse patterns, "true vs. sounds true".

**What this enables**
- Fluent, natural-sounding text in virtually any style or format
- Rapid synthesis of ideas across distant fields
- Strong performance on tasks resembling what the model has seen before
- Coherent continuation of any thread (a story, an argument, a block of code)

**Where it characteristically fails**
- **Hallucination:** the plausible continuation isn't always the true one
- **Confabulation:** fills gaps with plausible material rather than flagging them
- **Inconsistency:** sampling means the same prompt can yield different outputs
- **Misplaced confidence:** smooth prose can wrap a guess

**Product features that push the edge out**
- **Citations & source grounding:** trace what's backed vs. generated
- **Uncertainty signalling:** the model flags its own shakiness
- **Constrained generation / skills:** narrow the space where fabrication sneaks in

## Key takeaways: autocomplete at scale

- Next Token Prediction refers to the fact that generative AI writes answers word by word based on what tends to follow what.
- **Capability zone:** tasks that resemble patterns the model has seen many times (summarizing, reformatting, explaining common concepts).
- **Limitation zone:** novel or sparse territory, and anywhere the task requires distinguishing "true" from "sounds true".
- **Fabrication concentrates in specificity:** names, dates, statistics, citations, URLs, quotes. The more precise a claim, the more it warrants verification.
- Product features like citations, uncertainty signalling, constrained generation, and **generator-verifier loops** exist specifically to push this limitation further out.
- **4D connection:** Next Token Prediction is the foundation of **Discernment**. Knowing the output was generated tells you exactly what kind of scrutiny to apply.

## Exercise: The verification test

Pick the task where you have the most domain expertise, and write down five checkable facts (job title, publication date, statistic, product spec, quote, URL).

1. **Capability zone:** ask the AI to explain a well-known concept in your domain. Note the fluency; spot-check the content.
2. **Specificity under pressure:** ask for five checkable specifics (sources, author, exact figures, URL). Verify each and score out of five. Note how confident it sounded when fabricating.
3. **Sampling in action:** run the same request in a fresh conversation and compare. The variation is Next Token Prediction's sampling at work.

Stretch: re-run probe 2 with citations enabled (e.g. Research mode in Claude) and compare scores.

## Reflection

- Would you have caught fabrications in a domain you didn't know well?
- Which tasks sit in the capability zone, and which push into specificity that needs verification?
