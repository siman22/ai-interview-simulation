# Try it out: Context Degradation (Working Memory)

- Course: Anthropic Academy, *AI Capabilities and Limitations* (Coursera), Module 4: Working Memory
- Source: https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/SYbjK/try-it-out
- License: Copyright 2026 Anthropic. CC BY-NC-SA 4.0.

An interactive explainer: **when more context makes things worse**.

## The instinct to give it everything

A natural instinct is to paste in the whole document, every message, all the context you can find. But, as anyone who has crammed for an exam knows, there's a limit to how much you can hold in mind, and **the things in the middle tend to disappear first**.

## The memory test

The learner sees 15 words, one at a time (about 1.5 seconds each), and tries to recall them.

## The U-shaped curve

The result has a name: the **serial position effect**, studied by psychologists for over a century. Items at the beginning benefit from **primacy** (rehearsed more), items at the end from **recency** (still fresh). The middle gets neither: **lost in the middle**.

**LLMs show the same pattern.** In 2023, Stanford researchers placed a key fact at different positions in a long context. Accuracy was highest at the very beginning or very end, and **dropped by more than 30%** when the fact was buried in the middle. This is structural: transformer attention patterns naturally weight the edges of the context window more heavily.

## What this means for prompting

Ask about page 11 of a pasted 20-page document and the model is more likely to miss it than something on page 1 or page 20.

- **Dangerous pattern:** system prompt → many chat messages → key instruction buried in the middle → more messages → latest user message.
- **Safer pattern:** system prompt → **key instruction up front** → chat messages → latest user message → **key instruction repeated**.

Practical advice: put your most important instructions at the **beginning and end** of the context. If a constraint absolutely must be followed, state it early in the system prompt and restate it near the end. Don't rely on the model to weigh everything in between equally.

## The bigger picture

Context degradation is why "just give it more context" isn't always the answer: every piece of context you add pushes others further into the middle, the **attention dead zone**. This is the core tension of **context engineering**: not just what to include, but where to put it and what to leave out.

**Key takeaway: more context ≠ better results.** The model's attention is finite. **Curate ruthlessly, place strategically, and repeat what matters.**
