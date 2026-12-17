# Try it out: Visualizing 1024D Space (Knowledge: embeddings and retrieval)

- Course: Anthropic Academy, *AI Capabilities and Limitations* (Coursera), Module 3: Knowledge
- Source: https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/MJfsF/try-it-out
- License: Copyright 2026 Anthropic. CC BY-NC-SA 4.0.

An interactive explainer: how multidimensional "nearness" works, i.e. **embeddings** and **similarity search**, the basis of retrieval (RAG).

## The problem with strings

Keyword search for "car" finds documents containing "car", but not "automobile", "vehicle" or "my Civic needs new brakes". For decades search matched **strings, not meaning**. Engineers patched this by hand: synonym dictionaries, stemming rules ("running" → "run"), click-pattern mining.

**Embeddings** changed this with the idea that **meaning can be a place**. Text is converted into coordinates so similar concepts end up near each other. This semantic map isn't built manually; it **emerges from training data**.

## Encoding (2D example)

Score documents on two dimensions, "how much does this relate to dinosaurs?" and "how much to roller coasters?": a children's dinosaur book, the Velocicoaster (a dinosaur-themed roller coaster) web page, and an encyclopedia. Documents about similar topics land near each other.

## Retrieval

Plot the **question** ("What's the best dinosaur-themed roller coaster?") on the same axes using the same logic, then retrieve the **nearest k items**. That is **similarity search** in a nutshell: multi-dimensional proximity instead of keyword matching or synonym tables.

## More dimensions

Two axes capture only two concepts. Adding a third (biology) gives each document three coordinates; the Velocicoaster page becomes (0.50, 0.90, 0.05). Humans can't picture a fourth dimension, but **the math keeps working**: each dimension adds a coordinate and another term to the distance formula. Real embedding models use **around a thousand dimensions** (1,024 in the example). "Find the nearest documents" still means the same thing.

## Unlabelled axes

Nobody chooses the 1,024 axes. Their meaning is **emergent and a black box**: you can't say "dimension 847 is the dinosaur axis". This makes the space harder to reason about: you can't interrogate why two texts landed near each other.

## Text as coordinates

An **embedding model** takes any string and outputs a **fixed-length list of numbers** (a vector), the same length whether the input is three words or three paragraphs. One chunk of text corresponds to one point in space. E.g. "work from home" → [0.23, -0.87, 0.41, …] and "Employees may work remotely up to two days per week with manager approval." → [0.71, 0.09, -0.33, …]: different words, but nearby meaning. (The example uses VoyageAI's embedding model.)

## Similarity

In practice, similarity search uses **cosine similarity**: it compares the **direction** two vectors point, not the straight-line distance. Range: **−1 opposite, 0 unrelated, 1 identical**. The Velocicoaster page and the dinosaur book point in very different directions. The encyclopedia lands in between everything: a jack of all trades, master of none.
