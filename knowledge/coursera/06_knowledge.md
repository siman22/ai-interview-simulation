# Knowledge

- Course: Anthropic Academy, *AI Capabilities and Limitations* (Coursera), Module 3: Knowledge
- Source: https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/kJU1l/knowledge
- Note: page text and interactive graphics only. The lesson video (about 5 min) has no transcript available.
- License: Copyright 2026 Anthropic. Builds on the AI Fluency Framework by Prof. Rick Dakan and Prof. Joseph Feller. CC BY-NC-SA 4.0.

## What you'll learn

- Explain how an AI model's knowledge is formed during training and why it has a **fixed cutoff**
- Predict which topics sit in the capability zone (**frequent, recent-in-training, consistent**) versus the edge (**rare, post-cutoff, niche, contested**)
- Identify **staleness, uneven coverage, inherited bias, and source amnesia** as characteristic knowledge failures
- Recognize **web search, retrieval/RAG, and tool use** as the product features that address this limitation

## Video: Understanding knowledge gaps in AI models (5 min)

The model knows what it was exposed to during training, and only that. No real-time browsing by default, no lived experience, and a hard stop at the knowledge cutoff. The practical question isn't "does the AI know this?" but "**how well-represented was this in what it read?**"

## Interactive activity: Knowledge

**Question: What does AI actually know?**

*Before you read:* "You ask AI to explain a news event from last week. How closely do you need to check the result?" The typical placement is **Verify carefully**: last week's news is after the training cutoff, so the model is working from guesses unless it has web search.

- **Capability end:** frequent, recent-in-training, consistent: mainstream topics, popular languages.
- **Limitation end:** rare, post-cutoff, niche, local, or contested topics.

**What this enables**
- Extraordinarily broad general knowledge
- Deep competence in well-represented domains
- Connections across fields (embeddings: related concepts cluster together)

**Where it characteristically fails**
- **Knowledge cutoff:** nothing after training ended is there
- **Staleness:** true-at-training-time isn't true-now
- **Uneven coverage:** niche domains and local knowledge suffer
- **Inherited bias:** defaults reflect the training data's blind spots
- **Source amnesia:** "I read this somewhere" isn't a citation

**Product features that push the edge out**
- **Web search:** works around the cutoff for time-sensitive questions
- **Retrieval (RAG) / MCPs:** draw on material never trained on
- **Tool use:** call out to real calculators, databases, APIs
- **Explicit cutoff disclosure:** you know what to double-check

## Key takeaways: what the model read, and when it stopped reading

- What generative AI knows comes entirely from training data and is **frozen at the knowledge cutoff**. Without tools, it has no access to any information after that date.
- **Capability zone:** topics that appeared frequently, recently (within training), and consistently in training data.
- **Limitation zone:** rare, post-cutoff, niche, local, or contested topics.
- **Characteristic failures:** staleness, uneven coverage, inherited bias in what counts as "default" or "normal", and inability to attribute where knowledge came from (source amnesia).
- Web search, retrieval (RAG/MCPs), and tool use exist specifically to patch these gaps by giving the model access to information it was never trained on.
- **4D connection:** knowledge unevenness is core to **Delegation**. Understanding where the model is well-stocked versus thin tells you when to hand off, when to supply context yourself, and when to go elsewhere.

## Exercise: The outsider test

For one task, write down two mainstream topics, two niche/local/recent topics, and one "default assumption" outsiders often get wrong. Then:

1. **Coverage:** ask about a mainstream and a niche topic; compare depth and accuracy, and whether the AI signals uncertainty differently or sounds equally confident.
2. **Staleness:** ask about something that changed recently in your field (regulation, tool release, leadership change). Does it acknowledge the cutoff, present stale information as current, or decline?
3. **Default assumptions:** ask a question that reveals whether the AI defaults to the outsider's view (e.g. "describe the typical customer").

Annotate your task list: can you lean on the model's knowledge, or must you bring the knowledge yourself via context, documents or search? Stretch: re-run the staleness probe with web search on. That is retrieval in action.

## Reflection

- Where do you need to supply context rather than assume the model has it?
- Did the default-assumption probe surface anything surprising?
