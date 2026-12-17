# Try it out: Text Your Friend Markov (Next Token Prediction)

- Course: Anthropic Academy, *AI Capabilities and Limitations* (Coursera), Module 2: Next Token Prediction
- Source: https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/IYbol/try-it-out
- License: Copyright 2026 Anthropic. CC BY-NC-SA 4.0.

An interactive explainer that builds a tiny next-word predictor (a **Markov chain**), "the 100% interpretable next-token generator", and compares it with an LLM.

## The game

Phone keyboards suggest the next word. Writing a message using only the suggestions feels like a "me-bot", because the suggestions come from your own usage patterns. The algorithm behind it is surprisingly simple.

## Training a Markov model

Train on a handful of messages ("i think we should probably ship it", "i think that sounds good", "i think we should probably wait", "we should check with the team", "that sounds good to me") by **tallying which word follows which**.

- The resulting map of connections is a **frequency table** (transition matrix). Normalize each row and you get a **probability distribution of what comes next**. For example, after "probably": ship 50%, wait 50%.
- Picking the next word from that distribution is called **sampling**, the same term used for modern language models like Claude.
- More training messages give more contexts and transitions, so better predictions.

## The knobs: sampling strategies

How should code choose the next word?
- Always pick the highest-probability word (greedy)
- Pick semi-randomly according to the probabilities
- Pick according to probabilities but boost the most likely choices (lower temperature)
- Ignore anything below a probability threshold
- Only consider the top N options (top-k)
- "Goblin mode": ignore probabilities and pick at random

These sampling strategies are more or less the same sampling constraints developers pass to Claude.

## The bridge: Markov chain vs. LLM

| Step | Markov chain | LLM |
| --- | --- | --- |
| 1. Read context | the last word only | the entire conversation so far |
| 2. Compute distribution | look up one row in a table | forward pass through billions of parameters (attention, embeddings, feed-forward layers…) |
| 3. Sample next token | e.g. we 32%, the 16%, i 11% | the same process |

- **Sampling is the same**; the output in both cases is a probability distribution over likely next words or tokens.
- **Training is radically different.** A lookup table explodes exponentially (vocabulary^N rows) as context grows; LLMs learn a function instead, trading the **explainability** of simple tallies for far more context and capability.

## History

Markov published the idea in **1906**. Around 2010, n-gram models powered phone next-word prediction (SwiftKey, Apple QuickType). From about 2015, neural networks (first RNNs, then **transformers in 2017**) replaced table lookup with a learned function.
