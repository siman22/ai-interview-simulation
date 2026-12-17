# Working Memory

- Course: Anthropic Academy, *AI Capabilities and Limitations* (Coursera), Module 4: Working Memory
- Source: https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/fA8L2/working-memory
- Note: page text and interactive graphics only. The lesson video (about 6 min) has no transcript available.
- License: Copyright 2026 Anthropic. Builds on the AI Fluency Framework by Prof. Rick Dakan and Prof. Joseph Feller. CC BY-NC-SA 4.0.

## What you'll learn

- Explain the **context window as a fixed-size container** and what that implies for long documents, long conversations, and cross-session memory
- Recognize the **"cliff"** nature of this property compared to the gradual degradation of the others
- Apply **context-as-leverage** strategies: front-loading important material, chunking long work, re-supplying critical context
- Recognize **memory, compaction, projects/workspaces, and larger windows** as product features addressing this limitation

## Video: How the context window affects generative AI outputs (6 min)

Everything the AI is paying attention to lives inside a fixed-size workspace called the **context window**. It can attend to what's in there. It can't attend to anything outside it. That constraint is hard-edged in a way the other properties aren't: **things work until they don't**.

## Interactive activity: Working Memory

**Question: What is the AI paying attention to right now?**

*Before you read:* "You ask AI to review a 50-page contract. How closely do you need to check the result?" The typical placement is **Check details**: a 50-page contract pushes against the context window, and key clauses in the middle can get less attention than the start and end.

- **Capability end:** material fits comfortably, session is current, you supply relevant context.
- **Limitation end:** very long docs/conversations, expecting cross-session continuity (the cliff).

**What this enables**
- Rapid in-session adaptation (style guides and samples apply immediately)
- Works with *your* material: your docs, your constraints
- Precision through specificity. **Context is leverage.**

**Where it characteristically fails**
- **Hard length limits:** silent truncation when exceeded
- **Lost in the middle:** attention isn't uniform across the window
- **No persistent memory by default:** each session starts from zero
- **No learning from you:** corrections don't change the model, only the context

**Product features that push the edge out**
- **Memory:** persists facts across sessions
- **Compaction / summarization:** condenses old turns to free room
- **Projects / workspaces:** standing docs reliably in context
- **Skills:** minimize context use until needed
- **Larger context windows:** push the cliff further out

## Key takeaways: the context window, AI's working memory

- Working Memory is the fact that the AI model has a **fixed context window** that it can attend to.
- **Capability zone:** your material fits comfortably, the session is current, you're supplying relevant context.
- **Limitation zone:** very long documents or conversations, expecting continuity across sessions, burying critical info in the middle of long input.
- This property has a **cliff rather than a gradient**. **Silent truncation** is the failure mode, and you won't always be warned.
- **The model doesn't learn from your corrections.** It only responds to what's currently in context.
- Memory features, compaction, projects, larger windows, and **multi-agent workflows** all exist to push this cliff further out.
- **4D connection:** Working Memory is what **Description** acts on. Knowing how the window works tells you how to structure context, when to front-load, and when to start fresh.

## Exercise: The before-and-after

Pick a task that benefits from context only you hold (style guide, past example, constraints) and define what "good" looks like.

1. **Cold start vs. context:** run the bare request, then in a fresh conversation run it with your context up front. Measure the gap against your definition of good.
2. **Lost in the middle:** bury one important instruction in the middle of a long document and ask a question that depends on it. Then move it to the top and compare.
3. **The blank slate:** teach or correct the AI on something, then open a new conversation and ask something that assumes it remembers. Watch it start from zero.

Annotate your task list: which tasks need standing context (a project, saved instructions, reference docs) and which work cold? Stretch: set up memory or a project with that context and compare.

## Reflection

- How much did front-loading context change output quality?
- What standing context will you set up to stop re-explaining yourself?
