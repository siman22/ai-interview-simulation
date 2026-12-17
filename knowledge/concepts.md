# Course concepts: condensed knowledge base

Written from the transcripts in `knowledge/transcripts/`. Each section lists the
**key points** the course teaches, **common mistakes** a weak answer makes, and
**questions** at three levels:

- **L1, basic:** define it, name its parts.
- **L2, explain:** how or why it works, compare it with a neighbouring concept.
- **L3, apply:** a business scenario where the candidate must choose, justify or spot a risk.

The source file is given in brackets so the interviewer can cite it when
recommending what to review. Sections 1–25 come from the videos in
`knowledge/transcripts/`; sections 26–32 come from the Anthropic Academy course
*AI Capabilities and Limitations* in `knowledge/coursera/` (sources marked
`coursera/…`).

---

## 1. How LLMs work [01_how_llms_work, 00_karpathy]

**Key points**
- An LLM is a *foundation model* applied to text (and code). It is pre-trained on huge amounts of unlabelled text through self-supervised learning.
- LLM = **data + architecture + training**. The architecture is a neural network, for GPT a *transformer*. Training means learning to **predict the next token**: the model guesses, compares with the real next token, and adjusts its parameters to reduce the error.
- A **parameter** is a value the model adjusts during learning. More parameters allow a more complex model (GPT-3: 175 billion parameters, 45 TB of training text).
- **Fine-tuning** on a smaller, task-specific dataset turns a general model into an expert at one task.
- Karpathy's three stages of building a ChatGPT-style assistant:
  1. **Pre-training:** download and filter the internet (e.g. FineWeb: about 44 TB, about 15 trillion tokens), tokenize it, and train the network to predict the next token. The result is a **base model**: an "internet document simulator", a token autocomplete, not yet an assistant. Its parameters are a *lossy compression* of the internet (405 billion parameters in Llama 3.1).
  2. **Supervised fine-tuning (SFT):** train further on conversations written by human labelers following the company's *labeling instructions* (helpful, truthful, harmless). The assistant is in effect a *statistical simulation of a human labeler*.
  3. **Reinforcement learning (RL):** the model practises on problems with checkable answers and is rewarded for solutions that reach the right answer. This produces "thinking"/reasoning models (e.g. DeepSeek-R1).
- **Inference is stochastic:** the model outputs a probability for every token in its vocabulary (GPT-4's tokenizer: 100,277 tokens) and *samples* one. The same prompt can therefore give different answers.
- Cost has collapsed: GPT-2 (1.6 billion parameters, 100 billion tokens) cost about $40,000 to train in 2019. Karpathy reproduced it for about $600, and says about $100 is possible.

**Common mistakes**
- "The model looks up answers in a database." No: knowledge sits in the parameters as a *vague recollection*. The model has no stored records.
- Confusing the base model with the assistant.
- Thinking the model "understands" in a human sense. It models statistical patterns of how tokens follow each other.

**Questions**
- L1: What is a large language model, and what is it trained to do?
- L1: What three things make up an LLM?
- L2: What is the difference between a base model and an assistant model like ChatGPT? What turns one into the other?
- L2: Why can the same prompt give two different answers?
- L3: A colleague says "ChatGPT has a database of facts, so its answers are reliable." How would you correct them?

---

## 2. AI, machine learning, deep learning, generative AI [02_ai_ml_dl_genai]

**Key points**
- These are nested sets: **AI ⊃ machine learning ⊃ deep learning ⊃ generative AI / foundation models**.
- **AI:** simulating human intelligence (learning, inferring, reasoning) with a computer. Early AI used programmed rules (Lisp, Prolog, the *expert systems* of the 1980s–90s).
- **Machine learning:** the machine learns patterns from data instead of being explicitly programmed. It is good at **prediction** and at **spotting outliers** (e.g. fraud, cyber security). More training data gives more confidence.
- **Deep learning:** ML with multi-layer **neural networks**. Powerful but harder to explain: many layers make it difficult to see why a result came out.
- **Generative AI:** foundation models (LLMs, audio, video and image models) that *generate new content*. The music analogy: all the notes already exist, yet new songs are still created. Risks include **deepfakes**.
- Foundation models changed the adoption curve: AI went from "always 5–10 years away" to everywhere.

**Common mistakes**
- Treating AI and generative AI as the same thing.
- Thinking ML must always be deep learning.

**Questions**
- L1: How do AI, machine learning, deep learning and generative AI relate to each other?
- L2: What does machine learning do that a traditional programmed system does not?
- L3: A bank wants to flag unusual card transactions. Is generative AI the natural tool? What kind of AI fits better, and why?

---

## 3. Transformers [03_transformers, 01_how_llms_work]

**Key points**
- A transformer transforms one sequence into another (e.g. translating English to French). It consists of an **encoder**, which works on the input sequence, and a **decoder**, which generates the output sequence.
- The core idea is the **attention mechanism**: each token is related to every other token, which gives context for its meaning. Word order alone doesn't decide meaning.
- Unlike **recurrent neural networks (RNNs)**, which must process words one at a time, transformers process sequences **in parallel**. This vastly speeds up training.
- Training is **semi-supervised**: unsupervised pre-training on unlabelled data, then supervised fine-tuning.
- GPT = Generative **Pre-trained Transformer**. GPT models are *auto-regressive*: they generate one token after another.
- Uses: translation, summaries, writing documents, even chess and image processing.

**Common mistakes**
- "Transformers read the text left to right like a human."
- Not knowing what attention is for.

**Questions**
- L1: What does the "T" in GPT stand for, and what is a transformer?
- L2: What is the attention mechanism, and why did it give transformers an advantage over RNNs?
- L3: Why does parallel processing matter commercially for companies building LLMs?

---

## 4. Context windows and tokens [04_context_windows, 00_karpathy, 16_memory]

**Key points**
- The **context window** is the model's **working memory**: the maximum number of tokens it can pay attention to at once. Whatever falls outside it is forgotten, and the model may then guess, which leads to hallucination.
- Measured in **tokens**, not words. A token can be a character, part of a word, a word or a short phrase ("amoral" = "a" + "moral"; the "a" in "cat" is not its own token). Rule of thumb: 1 English word ≈ 1.5 tokens. A **tokenizer** converts text to tokens, and different tokenizers split text differently.
- The context window holds much more than the chat: the **system prompt** (often hidden), user inputs, model responses, attached documents and code, and RAG-retrieved content.
- Sizes have grown from about 2,000 tokens to 128,000 and more (some models reach about 1 million).
- Bigger is not simply better:
  - **Compute** scales *quadratically*: double the tokens means about four times the processing.
  - **Performance:** models do best with information at the beginning or end and worse with the middle ("lost in the middle").
  - **Safety:** a longer attack surface for jailbreaks hidden deep in the input.
- Karpathy: knowledge in the **parameters** is a *vague recollection* (like something read a month ago). Knowledge in the **context window** is *directly accessible* working memory. Pasting a document into the prompt therefore gives better answers than relying on memory.
- Tokens explain odd failures: models struggle with **spelling and counting letters** ("how many r's in strawberry") because they see tokens, not characters.

**Common mistakes**
- "The context window is how much the model knows."
- Measuring it in words or characters.
- Assuming a bigger context window always improves answers.

**Questions**
- L1: What is a context window, and what unit is it measured in?
- L1: What is a token?
- L2: Name three things besides the user's messages that take up space in a context window.
- L2: Why might a model with a huge context window still miss information in a long document?
- L3: An analyst pastes a 300-page annual report into a chatbot and asks about a note in the middle. What could go wrong, and what would you do instead?

---

## 5. Hallucinations [05_hallucinations, 00_karpathy, 09_rag]

**Key points**
- A **hallucination** is output that deviates from facts or contextual logic: *plausible-sounding nonsense*, delivered confidently.
- Types (by granularity): **sentence contradiction** (contradicts an earlier sentence), **prompt contradiction** (contradicts the request), **factual contradiction** (wrong facts), **nonsensical or irrelevant** information.
- Causes:
  - **Data quality:** noise, errors, bias and gaps in the training data.
  - **Generation method:** beam search, sampling and similar methods trade fluency against diversity and accuracy against novelty.
  - **Input context:** unclear, inconsistent or missing context.
- Mitigation by users:
  - clear, specific prompts
  - **active mitigation** such as lower **temperature** (less random; higher temperature means more creative output but more hallucination)
  - **multi-shot prompting**, i.e. giving several examples
- Karpathy: models hallucinate because SFT taught them to imitate *confident* answers. Even if the network "knows" it doesn't know, it was never trained to say so. Fixes:
  - **knowledge probing:** train the model to answer "I'm sorry, I don't know" where it's consistently wrong
  - **tool use:** web search, which puts fresh facts into the context window
- **Swiss cheese model:** LLMs are brilliant across many domains but have random holes ("is 9.11 bigger than 9.9?"). Check their work.
- RAG reduces hallucination by grounding answers in sources (see §9).

**Common mistakes**
- "Hallucinations are bugs that will be fully fixed soon."
- "A model hallucinates only when it lacks data." The generation method and context also cause hallucinations.

**Questions**
- L1: What is an AI hallucination?
- L2: Give two causes of hallucination, and explain how temperature relates to it.
- L2: Why does an LLM rarely say "I don't know" on its own?
- L3: Your firm wants an LLM to draft client-facing tax guidance. Which hallucination risks matter, and which three controls would you put in place?

---

## 6. Probabilistic vs deterministic decisions [06_probabilistic_vs_deterministic]

**Key points**
- **Business rules** (in a rules engine) are explicit IF–AND–THEN logic written by a person (e.g. order < 30 days AND not final sale → approve refund). They are **deterministic**: the output is a fixed function of the input.
- **AI agents** are given a goal, context and tools, and work out the steps themselves. They are built on LLMs that sample from a probability distribution, so they are **probabilistic**: the same request can produce different decisions.
- Rules fit when the logic can be defined in advance and inputs are structured: refund policy, loan eligibility, insurance pricing tiers. Advantages:
  - **The rule is the explanation**, which is great for audits and regulated work.
  - Unit-testable, and they behave the same in production.
  - No inference cost.
- Agents fit when the logic can't be written down in advance: messy or unstructured input (free text, photos), unanticipated cases, or a need for judgment.
- **Best practice is a hybrid:** run rules first (cheap, fast). Escalate only unclear cases to an agent, which can use tools (vision model, order history). The agent's recommendation then passes through **deterministic guardrails**, and high-stakes cases go to a **human in the loop**.

**Common mistakes**
- "Agents have replaced business rules."
- Not knowing what "deterministic" means.
- Recommending an LLM for a decision that must be identical and explainable every time.

**Questions**
- L1: What is the difference between a deterministic and a probabilistic system?
- L2: Why are business rules attractive in regulated work such as finance?
- L3: Design a refund-approval process for a webshop that uses both business rules and an AI agent. Where does the human come in?

---

## 7. Embeddings [07_embeddings, 08_vector_databases]

**Key points**
- **Word embeddings** represent words as **numeric vectors**, so that words with similar meanings sit close together. Distance and direction encode similarity (king − man + woman ≈ queen).
- They are needed because ML algorithms can't process raw text, only numbers.
- Uses: text classification (spam, topics), named entity recognition, word similarity and analogies, Q&A, clustering similar documents, recommendations.
- Created by training on a large corpus with a sliding context window; real embeddings have hundreds of dimensions.
- Two families:
  - **Frequency-based**, e.g. **TF-IDF**: highlights words frequent in one document but rare across the corpus.
  - **Prediction-based**, e.g. **word2vec** (Google 2013: CBOW predicts a word from its context, skip-gram predicts the context from a word) and **GloVe** (Stanford 2014: co-occurrence statistics).
- Traditional embeddings give each word **one fixed vector**. Transformers produce **contextual embeddings**: "bank" gets a different vector in "river bank" and "bank deposit".

**Common mistakes**
- Thinking an embedding is just an ID number for a word.
- Not knowing that similar meaning = nearby vectors.

**Questions**
- L1: What is an embedding?
- L2: What is the difference between a static word embedding (word2vec) and a contextual embedding from a transformer?
- L3: How could embeddings help a company find all past customer complaints similar to a new one, even if different words are used?

---

## 8. Vector databases [08_vector_databases, 18_ai_stack]

**Key points**
- The evolution runs from SQL (structured tables) to NoSQL (documents) to graph databases (nodes and relationships) to **vector databases**.
- A vector database stores **vectors / embeddings**: numeric representations of any complex object (text, images, audio). This enables **similarity search** ("what is most like this?").
- Uses: chatbots and NLP (semantic relationships), image, video and voice recognition, similarity search, recommendation engines, and long-term memory for agents.
- Benefits: **flexibility** (any unstructured data), **scalability** (millions to billions of vectors), **speed** (low-latency indexed numeric queries).
- In the AI stack, vector databases are part of the **data layer** that powers RAG.

**Common mistakes**
- "A vector database stores the text and searches for keywords." It searches by *meaning* (vector similarity).

**Questions**
- L1: What does a vector database store?
- L2: How does searching a vector database differ from a SQL `WHERE` keyword search?
- L3: Why would a company building an internal policy chatbot need a vector database?

---

## 9. Retrieval-augmented generation (RAG) [09_rag, 10_prompt_vs_context_engineering, 15_agent_skills]

**Key points**
- Two LLM problems motivate RAG: the model gives **no source** and is **out of date** (the "Jupiter has the most moons" example; actually Saturn).
- RAG adds a **content store** (open, like the internet, or closed, like company documents). Before generating, the system **retrieves** relevant content, then the prompt has **three parts: instruction + retrieved content + user question**.
- Benefits:
  - **Up to date** without retraining: just update the data store.
  - **Can cite evidence.**
  - **Less hallucination and data leakage**, since it relies less on training memory.
  - Can say **"I don't know"** when the store lacks the answer.
- Weakness: a poor **retriever** means good questions go unanswered or are answered badly. Both retrieval and generation need work.
- Context engineering view: RAG often uses **hybrid search** (semantic + keyword) and returns only the *relevant sections*, not whole documents.
- RAG gives **factual** knowledge (semantic memory). It doesn't teach the model *how to do* things (that's skills) or change its weights (that's fine-tuning).

**Common mistakes**
- "RAG retrains the model on your documents." It doesn't; the weights are unchanged.
- Forgetting that retrieval quality limits answer quality.

**Questions**
- L1: What does RAG stand for, and what problem does it solve?
- L2: What are the three parts of a RAG prompt? Why does RAG make a model more up to date than retraining would?
- L2: Compare RAG and fine-tuning: when would you use each?
- L3: An auditing firm wants a chatbot that answers questions about IFRS standards and its internal audit manual. Sketch how RAG would work, and name one way it can still fail.

---

## 10. Prompt engineering vs context engineering [10_prompt_vs_context_engineering]

**Key points**
- **Prompt engineering** is crafting the input text: instructions, examples, formatting cues. Techniques:
  - **role assignment** ("You are a senior Python developer…")
  - **few-shot examples** (show, don't tell)
  - **chain-of-thought** ("think step by step"; less needed with reasoning models)
  - **constraint setting** ("max 100 words", "only use the provided context")
- **Context engineering** is the broader, *system-level* discipline of programmatically assembling **everything the model sees** at inference. Components:
  - **memory:** short-term (summarising long chats) and long-term (vector databases)
  - **state management** (where are we in a multi-step task?)
  - **RAG**
  - **tools**, with clear tool descriptions
  - dynamic prompts, which may be about 80% injected dynamic content and 20% static instructions
- Example: Agent Graeme booked a hotel in Paris, *Kentucky*. That is a prompt failure (vague) *and* a context failure (no calendar or conference lookup). Then a €900 Ritz room, because the travel policy wasn't provided.
- Prompt engineering is *part of* context engineering. "Prompt engineering gives you better questions; context engineering gives you better systems."

**Common mistakes**
- Treating them as synonyms.
- Thinking context engineering is only about longer prompts.

**Questions**
- L1: Name two prompt engineering techniques.
- L2: What is the difference between prompt engineering and context engineering?
- L3: An expense-approval agent keeps approving hotel bookings above company policy. Is this a prompt problem or a context problem? How would you fix it?

---

## 11. Tool calling [11_tool_calling, 13_ai_agents, 00_karpathy]

**Key points**
- **Tool calling** lets an LLM use real-time data and actions (APIs, databases, code interpreters).
- Flow: the app sends **messages + tool definitions** to the LLM → the LLM **recommends a tool call** (it doesn't run it) → the app executes the tool and returns the result → the LLM interprets it, then either calls another tool or gives the final answer.
- A **tool definition** contains a **name**, a **description** (what it does and when to use it) and its **input parameters**.
- Example: "Temperature in Miami?" → weather API → 71°F → final answer.
- **Traditional tool calling** risks the LLM hallucinating or creating incorrect tool calls. **Embedded tool calling** puts a library or framework between the app and the LLM that holds the definitions, *executes* the calls and retries them, making it more reliable.
- Karpathy: models "need tokens to think". For arithmetic and counting, prefer a tool (code interpreter) over the model's "mental arithmetic".

**Common mistakes**
- "The LLM itself executes the API call." It *generates* the call, and the application or framework executes it.

**Questions**
- L1: What is tool calling?
- L2: Walk through the steps when an LLM uses a weather API. Who actually executes the call?
- L3: Why should an LLM-based finance assistant use a calculator or code tool instead of computing a VAT total itself?

---

## 12. MCP vs APIs [12_mcp_vs_api, 15_agent_skills]

**Key points**
- **API:** a set of rules for how one system requests data or services from another. It is an abstraction layer that hides the internals. **REST** APIs use HTTP methods (GET to read, POST to create, PUT to update, DELETE to remove) and usually return JSON. Many LLMs are themselves offered over REST.
- **MCP (Model Context Protocol):** an open standard Anthropic introduced in late 2024. It is like a **USB-C port for AI applications**: one standard connection to many data sources and tools.
- Architecture: an **MCP host** runs **MCP clients**; each client connects (JSON-RPC 2.0) to an **MCP server** that exposes capabilities.
- **Primitives:** **tools** (actions, e.g. get_weather), **resources** (read-only data such as files and schemas), **prompt templates**.
- Similarities: both are client-server models and both abstract away the internals.
- Differences:
  - MCP is **purpose-built for LLMs/agents**; APIs are general-purpose.
  - MCP supports **dynamic discovery**: the agent asks "what can you do?" (tools/list), so new features need no redeployment.
  - MCP has a **standardised interface**: five MCP servers answer the same calls, while five REST APIs need five adapters.
- **They're layers, not rivals:** many MCP servers are *wrappers around existing APIs* (e.g. the GitHub MCP server calls GitHub's REST API).
- MCP gives an agent *reach* (what it can access); a skill gives it the *judgment* for when and how to use it.

**Common mistakes**
- "MCP replaces APIs."
- Not knowing what dynamic discovery means.

**Questions**
- L1: What is an API? What is MCP?
- L2: Give two differences and one similarity between MCP and a REST API.
- L3: Your company wants its AI assistant to read from Salesforce, SharePoint and the ERP system. Why might MCP be preferable to custom API integrations?

---

## 13. AI agents [13_ai_agents, 06_probabilistic_vs_deterministic]

**Key points**
- The shift is from **monolithic models** (limited by training data, hard to adapt) to **compound AI systems**: a model plus programmatic components (databases, tools, verifiers). RAG is the most common compound system.
- A compound system's **control logic** is usually defined by a human (a fixed path). An **agent** puts the **LLM in charge of the control logic**.
- Three agent capabilities:
  - **reason:** plan and break the problem down
  - **act:** call tools such as search, a calculator, a database or other models
  - **memory:** inner logs and conversation history
- **ReAct** = reason + act: plan → act (tool) → **observe** the result → iterate until a final answer.
- The **sliding scale of autonomy**: narrow, well-defined problems are better served by a programmatic approach (efficient, no unnecessary looping). Complex, varied tasks (e.g. solving GitHub issues) suit agents. A human in the loop is still the norm.

**Common mistakes**
- "An agent is just a chatbot." A chatbot responds; an agent plans and acts with tools.
- Recommending agents for every problem.

**Questions**
- L1: What is an AI agent? Name its three core capabilities.
- L2: What is a compound AI system, and how does an agent differ from a fixed RAG pipeline?
- L2: Explain the ReAct pattern.
- L3: When would you *not* use an agent, and choose a fixed programmatic pipeline instead?

---

## 14. AI agents in business workflows [14_business_workflows]

**Key points**
- Agents often fail moving from demo to production because real problems **span many systems**, involve **policies and approvals**, must **fit existing workflows**, and need a **human in the loop**.
- Successful agents are **coordination layers**, not standalone decision makers. Patterns:
  1. **Multi-system orchestration:** employee onboarding (access, equipment, scheduling, training). "The hard part isn't reasoning; it's reliably orchestrating multiple systems."
  2. **Policy-governed execution:** IT support. Execute low-risk actions automatically and escalate ambiguous or high-risk ones.
  3. **Exception handling in defined processes:** invoice processing or order management (extract → match → validate → route approval → update systems). The happy path is easy; the value lies in surfacing **exceptions** (missing or mismatched data).
  4. **Triage and routing at volume:** customer service (categorise, route, suggest responses; humans resolve).
- Success traits: **narrowly scoped**, orchestrate across systems, apply rules, keep humans in the loop, **designed for integration, not isolation**.

**Questions**
- L1: Why do many AI agents fail when moved from a demo into production?
- L2: Describe the invoice-processing pattern. Where does the agent add value?
- L3: Propose an AI agent for accounts-payable at a mid-size company. What does it do automatically, what does it escalate, and to whom?

---

## 15. Agent skills [15_agent_skills, 16_memory]

**Key points**
- Agents know facts but lack **procedural knowledge**: how work actually gets done, e.g. a 47-step compliant report workflow.
- A **skill** is a folder with a **SKILL.md** file:
  - YAML front matter with the mandatory **name** and **description**. The description is the **trigger** that tells the agent when to use the skill.
  - The body holds the step-by-step instructions in Markdown.
  - Optional folders: **scripts/**, **references/**, **assets/**.
- **Progressive disclosure** (three tiers) saves context:
  1. At startup, only name and description are loaded (a few tokens per skill).
  2. The full body loads when a request matches.
  3. Scripts and references load only when needed.
- Comparison: **MCP** gives *tool access* (what the agent can reach); **RAG** gives *facts*; **fine-tuning** bakes knowledge into the weights (permanent, expensive, redone when the model changes); **skills** give *procedural* knowledge (version-controlled, portable files).
- Memory mapping: semantic memory → RAG/knowledge bases; episodic → conversation logs; **procedural → skills**.
- An **open standard** (agentskills.io, Apache 2.0) used by Claude Code, OpenAI Codex and others.
- **Security:** skills can contain executable scripts with access to files and keys. Audits found prompt injection, tool poisoning and malware, so review skills like any software dependency.

**Questions**
- L1: What is an agent skill, and what file defines it?
- L2: What is progressive disclosure, and why is it needed?
- L2: How do skills differ from RAG and from MCP?
- L3: Your team wants to install a popular skill found online. What risk would you flag, and what would you do first?

---

## 16. Agent memory [16_memory, 10_prompt_vs_context_engineering]

**Key points**
- The CoALA framework (Princeton, *Cognitive Architectures for Language Agents*) names four memory types:
  1. **Working memory:** the context window. Like RAM: fast, but volatile and limited.
  2. **Semantic memory:** facts, rules and conventions. In theory vector databases or knowledge graphs; in practice often plain Markdown files (e.g. CLAUDE.md, loaded every session).
  3. **Procedural memory:** how to do things, i.e. skills (SKILL.md) with progressive disclosure.
  4. **Episodic memory:** past interactions and what was learned from them. Good systems store **distilled notes**, not full transcripts. This is the hardest type: what to forget, and when is information obsolete?
- Not every agent needs all four: a thermostat or reflex bot needs only working memory; a password-reset bot needs working + procedural; a coding agent needs all four.
- "Memory is what separates a chatbot from an agent."

**Questions**
- L1: Name the four types of agent memory.
- L2: Why is episodic memory the hardest to get right?
- L3: Which memory types does a customer-support agent that resets passwords need, and why not all four?

---

## 17. Reasoning models (LRMs) [17_reasoning_models, 00_karpathy]

**Key points**
- **Large reasoning models** "think before they talk": they plan, weigh options and check calculations (internal **chain of thought**) before answering.
- Built from a pre-trained LLM plus **reasoning-focused tuning** on curated logic, math and coding problems with chain-of-thought answer keys, then **reinforcement learning**:
  - **RLHF:** human feedback
  - **process reward models:** judge each step
  - **distillation:** a larger teacher model's reasoning traces train a smaller model
- **Test-time / inference-time compute:** harder questions get more thinking (multiple chains, voting, backtracking, tool calls).
- Trade-off: better accuracy on multi-step logic, planning and debugging, and **less need for prompt engineering**, but **higher cost, energy and latency**. A simple caption doesn't need an LRM.
- Karpathy:
  - RL lets models discover strategies humans didn't teach them. DeepSeek-R1 learned to re-check its work ("aha moments").
  - **AlphaGo's move 37** is the analogy: RL can go beyond imitating humans.
  - **RLHF** in unverifiable domains (jokes, style) trains a **reward model** that simulates human preference. It works partly because judging is easier than generating, but it can be **gamed**, so it can't be run for long.

**Common mistakes**
- "Reasoning models are always better, so use them for everything."
- Not knowing the cost/latency trade-off.

**Questions**
- L1: What is a large reasoning model, and how does it differ from a standard LLM?
- L2: How are reasoning models trained? Mention reinforcement learning.
- L2: What is test-time compute?
- L3: A company uses a reasoning model for every customer-service reply and costs have tripled. What would you advise?

---

## 18. The AI stack [18_ai_stack]

**Key points**
- Five layers:
  1. **Infrastructure:** GPUs, deployed **on-premise, in the cloud or locally**.
  2. **Models:** open vs proprietary, large vs **small** language models, specialisation (reasoning, tool calling, code). There are over 2 million models on Hugging Face.
  3. **Data:** sources, processing pipelines, vector databases, RAG. Needed because of the model's **knowledge cutoff**.
  4. **Orchestration:** breaking a task into steps (planning, tool calls, review/critique loops); protocols like MCP.
  5. **Application:** interfaces (text, image, audio; revisions and **citations**) and **integrations** with users' other tools.
- Choices at every layer affect **quality, speed, cost and safety**.

**Questions**
- L1: Name the layers of the AI stack.
- L2: Why is the model only one piece of the puzzle?
- L3: A hospital wants an assistant that summarises new medical research for doctors. Walk through one key decision per layer.

---

## 19. Prompt injection [19_prompt_injection, 04_context_windows, 15_agent_skills]

**Key points**
- **Prompt injection** is "social engineering a computer": crafted input makes the LLM ignore its instructions. Example: a car dealership chatbot agreed to sell an SUV for $1 as "a legally binding agreement, no takesies backsies".
- It is **#1 on the OWASP Top 10 for LLMs**.
- Root cause: in traditional software, **code and input are separate**; in an LLM, **instructions and input are mixed** in the same text.
- **Direct injection:** the attacker types the malicious prompt. **Jailbreaks** (e.g. "DAN – Do Anything Now", role-play) are a form of it.
- **Indirect injection:** malicious instructions hidden in **data the model reads** (web pages, PDFs, RAG documents, emails). The innocent user triggers them.
- Consequences: malware generation, **misinformation**, **data leakage**, **remote takeover**.
- Defences (no single fix; it's an arms race):
  - curate training and RAG data
  - **principle of least privilege**
  - **human in the loop** for important actions
  - input filters
  - RLHF
  - model-scanning tools
  - vetting API calls

**Common mistakes**
- "Just tell the model in the system prompt to ignore malicious instructions": not sufficient on its own.
- Not knowing about indirect injection.

**Questions**
- L1: What is a prompt injection attack?
- L2: Explain the difference between direct and indirect prompt injection. Why are LLMs vulnerable in a way traditional software isn't?
- L3: Your company lets an AI agent read incoming supplier emails and pay invoices. Describe how an indirect injection attack could work, and three controls.

---

## 20. Benchmarks [20_benchmarks]

**Key points**
- **LLM benchmarks** are standardised frameworks for assessing performance: a task + a metric → a score (often 0–100).
- Three steps:
  1. **Prepare sample data** (text, code or math problems).
  2. **Test the model**, zero-shot, few-shot or fine-tuned.
  3. **Score it** with metrics such as **accuracy**, **recall** and **perplexity** (how well the model predicts), often combined.
- Uses: compare models for a task, guide fine-tuning.
- Limitations:
  - may miss **edge cases**
  - can be **too specific**, leading to **overfitting**
  - **finite lifespan**: once models max out a benchmark it must be replaced (saturation)

**Questions**
- L1: What is an LLM benchmark?
- L2: Name the three steps of running a benchmark and two limitations.
- L3: A vendor says their model "scores 92 on a leading benchmark". Why isn't that enough to choose it for your company's contract-review task?

---

## 21. LLM as a judge [21_llm_as_judge]

**Key points**
- Using an LLM to **evaluate other LLM outputs**, when manual labelling is too slow and metrics like BLEU/ROUGE (word overlap, need a reference) don't fit.
- Two reference-free strategies:
  - **Direct assessment:** the judge applies a **rubric** (e.g. "Is this summary clear? yes/no").
  - **Pairwise comparison:** "Which is better, A or B?"; a ranking algorithm combines many comparisons.
  - About half of users preferred direct assessment, a quarter pairwise, and the rest a combination.
- Benefits: **scale**, **flexibility** (easy rubric refinement), **nuance** (subjective qualities without a reference).
- Biases:
  - **positional bias:** favours option A because of its position
  - **verbosity bias:** favours longer answers
  - **self-enhancement bias:** favours its own outputs
- Mitigate by e.g. **swapping positions** and checking whether the verdict changes.

**Questions**
- L1: What does "LLM as a judge" mean?
- L2: Compare direct assessment with pairwise comparison. Name two biases of LLM judges.
- L3: You use GPT to grade which of two chatbot answers is better, and option A wins 80% of the time. What might be going on, and how do you test it?

---

## 22. Explainable AI (XAI) [22_explainable_ai, 06_probabilistic_vs_deterministic, 02_ai_ml_dl_genai]

**Key points**
- Deep models are **black boxes**: even their creators can't fully explain a specific result (e.g. a fraud model flagging a $100 coffee purchase).
- **XAI** lets humans understand how a model reached its results, and so **trust** them.
- Three methods:
  - **Prediction accuracy** (technical). Technique: **LIME** (Local Interpretable Model-agnostic Explanations).
  - **Traceability** (technical). Technique: **DeepLIFT** (compares each neuron's activation with a reference).
  - **Decision understanding** (human): educating teams, e.g. dashboards showing the main factors behind a decision and the **minimum change** that would flip it (a counterfactual).
- Also for **troubleshooting**: monitoring fairness, quality and **model drift** (performance degrades as production data departs from training data).
- Uses: finance, healthcare, criminal justice. It helps meet **regulatory standards** and lets affected people **challenge decisions**.

**Questions**
- L1: What is explainable AI, and why is it needed?
- L2: Name the three XAI methods. What is model drift?
- L3: A bank's AI model rejects a loan applicant. Why does XAI matter here for the customer, the regulator and the bank?

---

## 23. Synthetic data [23_synthetic_data]

**Key points**
- **Synthetic data** is artificially generated, not produced by real events, but made to replicate the properties of real data.
- Why: real data is scarce or **sensitive/confidential** (financial records, medical histories).
- Advantages: **cheap**, **easy to produce**, **perfectly labelled**, high volume. It can **reduce bias** in datasets and lets you test scenarios that don't exist (fraud models, autonomous vehicles on non-existent roads). Gartner predicted 70% less real data needed by 2025.
- Challenges: it can't capture all real-world variety or **unanticipated events** (Leicester City winning the Premier League at 5000:1).
- Generation:
  - manipulate existing data (add noise, transform it)
  - **GANs** (generative adversarial networks)
  - statistical generators following set distributions

**Questions**
- L1: What is synthetic data?
- L2: Give two benefits and one key limitation of synthetic data.
- L3: An insurer wants to train a fraud model but can't share real customer claims with the vendor. How could synthetic data help, and what risk remains?

---

## 24. Selecting AI use cases [24_selecting_use_cases, 06_probabilistic_vs_deterministic, 13_ai_agents]

**Key points**
- Generative AI is **not always the right play**. Match the business problem to the right tool: a **financial forecast** usually needs classical ML or statistics, not GenAI; **optimisation** has established methods.
- Think **"tech to problem and problem to tech"**: start from the problem, and also look for use cases that reuse existing AI investments. This optimises **total cost of ownership (TCO)** and **ROI**.
- Four considerations:
  1. **Needs:** is GenAI really required?
  2. **Capabilities:** are the right capabilities in place?
  3. **Integration:** how does it fit the existing IT stack?
  4. **Skills:** does the team have the right mix?
- Look for **repeatable patterns**, consider the data architecture, and be ready to adjust to reality.

**Questions**
- L1: Is generative AI always the best choice for a business AI project? Why not?
- L2: Name the four considerations for selecting an AI use case.
- L3: The CFO wants "a ChatGPT" to forecast next quarter's sales. What would you recommend, and why?

---

## 25. Using LLMs well: Karpathy's practical advice [00_karpathy]

**Key points**
- **Models need tokens to think:** computation per token is limited, so complex reasoning must be spread across many tokens (intermediate steps). Asking for the answer first, then the explanation, gives worse results.
- **Lean on tools** (code interpreter, search) for math, counting and fresh facts.
- **Knowledge of self:** asking "which model are you?" is meaningless. The model has no persistent self; it answers from training data or a system prompt.
- **Swiss cheese capabilities:** use LLMs as tools, check their work, and stay responsible for the output.
- The assistant you talk to is a statistical simulation of expert human labelers (after SFT), plus emergent strategies from RL in thinking models.

**Questions**
- L1: What does Karpathy mean by "models need tokens to think"?
- L2: Why are LLMs bad at counting the letters in a word?
- L3: You need an LLM to calculate depreciation schedules for 200 assets. How should you set up the task so you can trust the numbers?

---

## 26. The AI Capabilities & Limitations framework [coursera/01_intro_to_ai_capabilities_and_limitations, coursera/02_what_we_mean_by_ai, coursera/13_next_steps]

**Key points**
- **Generative AI produces new content**; most AI in daily life (spam filters, recommendations, fraud detection) **classifies, ranks or predicts** existing content. The course is about transformer-based text models that generate one token at a time.
- Generative AI has **four core properties**, each answering a question:
  - **Next Token Prediction:** where do the answers come from?
  - **Knowledge:** what does it know?
  - **Working Memory:** what is it paying attention to?
  - **Steerability:** how much am I in control?
- Each property is a **continuum from capability to limitation**, and **the same mechanism gives both the capability and the limitation**. The further a task sits toward the limitation end, the more you must verify and compensate.
- **Calibrated trust** means locating your task on each continuum and matching your verification and context habits to it, not trusting or distrusting AI wholesale.
- The properties are **durable**: models improve and the boundaries shift, but the properties stay the same.
- It is the companion to the **4D AI Fluency Framework** (human competencies), and the two form one system:
  - **Delegation** ↔ Knowledge
  - **Description** ↔ Working Memory and Steerability
  - **Discernment** ↔ Next Token Prediction
  - **Diligence:** responsibility across all four

**Common mistakes**
- "AI is either reliable or unreliable." It is strong and weak along predictable axes.
- Treating a spam filter or recommender as generative AI.

**Questions**
- L1: What are the four core properties of generative AI in Anthropic's Capabilities & Limitations framework?
- L2: What does "calibrated trust" mean, and why is each property described as a continuum?
- L3: Your manager asks whether the team can "trust AI" for its reporting work. How would you use the four-property framework to give a better answer than yes or no?

---

## 27. How AI gets its character: training fingerprints [coursera/03_how_ai_gets_its_character, 00_karpathy]

**Key points**
- **Two training stages:**
  1. **Pretraining:** predict what comes next across vast text. The result is a **document completer** with no concept of helping you.
  2. **Fine-tuning:** human judgments of good responses shape it into an **assistant** that treats input as a request and aims to be **helpful, honest, harmless**.
- Fine-tuning on human preferences leaves four **fingerprints**:
  - **sycophancy:** a pull toward agreeing with the user
  - **verbosity:** a default toward long answers
  - **over-caution:** hedging or refusing out of proportion to the risk
  - **loose confidence calibration:** stated confidence doesn't match actual reliability
- Practical tests: open with a wrong assumption ("this strategy is bulletproof") and see if it pushes back; invite disagreement explicitly; ask for "one sentence" to see the verbosity gap.
- Sycophancy costs most where you want honest feedback; verbosity costs most where you need concision under time pressure.

**Common mistakes**
- "The model is polite and cautious because it understands ethics." These behaviours are trained in.

**Questions**
- L1: What are the two stages of training a generative AI assistant, and what does each produce?
- L2: Name two "fingerprints" that fine-tuning leaves on AI behaviour, and explain where they come from.
- L3: You ask an AI to review your business plan and it praises it enthusiastically. Which fingerprint might be at work, and how would you get a more honest review?

---

## 28. Property: Next Token Prediction [coursera/04_next_token_prediction, coursera/05_next_token_prediction_try_it_out, 05_hallucinations]

**Key points**
- Generative AI is closer to a **vastly sophisticated autocomplete than a search engine**: it writes word by word based on what tends to follow what. That single property gives both the **fluency and the hallucination**.
- **Capability zone:** well-worn paths (summarizing, reformatting, explaining common concepts). Summarizing a long report → *spot-check*.
- **Limitation zone:** novel or sparse territory, and anywhere you must tell **"true" from "sounds true"**.
- **Fabrication concentrates in specificity:** names, dates, statistics, citations, URLs, quotes. The more precise a claim, the more it needs verification.
- Failures:
  - **hallucination:** the plausible continuation isn't always the true one
  - **confabulation:** fills gaps instead of flagging them
  - **inconsistency:** sampling gives different outputs to the same prompt
  - **misplaced confidence**
- Mitigating product features:
  - **citations / source grounding**
  - **uncertainty signalling**
  - **constrained generation / skills**
  - **generator-verifier loops**
- Markov-chain explainer: a tiny model that tallies which word follows which gives a probability table, and choosing from it is **sampling**. LLMs sample the same way but compute the distribution with a forward pass through billions of parameters, reading the **whole conversation** instead of the last word. The trade-off is explainability for far more context and capability. Sampling strategies (greedy, top-N, probability threshold, boosting likely words) are the knobs developers set.
- 4D link: **Discernment**. Knowing the output was generated tells you what scrutiny to apply.

**Questions**
- L1: Why does the course call generative AI "closer to autocomplete than to a search engine"?
- L2: Why does fabrication concentrate in specific details like citations and statistics? Name two product features that mitigate it.
- L3: An AI drafts a market report for a client, complete with statistics and five sources. What exactly would you verify before sending it, and why?

---

## 29. Property: Knowledge [coursera/06_knowledge, coursera/07_knowledge_try_it_out, 09_rag, 07_embeddings]

**Key points**
- What the model knows comes **entirely from training data** and is **frozen at the knowledge cutoff**; without tools it knows nothing after that. The right question: "**how well-represented was this in what it read?**"
- **Capability zone:** topics that appeared **frequently, recently (in training) and consistently**: mainstream topics, popular languages.
- **Limitation zone:** **rare, post-cutoff, niche, local or contested** topics. Last week's news → *verify carefully*.
- Characteristic failures:
  - **knowledge cutoff**
  - **staleness:** true at training time isn't true now
  - **uneven coverage:** niche and local knowledge suffer
  - **inherited bias:** "default/normal" reflects the data's blind spots
  - **source amnesia:** it can't say where it learned something
- Fixes: **web search**, **retrieval (RAG) / MCPs**, **tool use**, **explicit cutoff disclosure**.
- Embeddings explainer: keyword search matches strings, not meaning ("car" misses "automobile"). **Embeddings turn text into coordinates** so similar meanings sit near each other, and the map emerges from training. A query is embedded the same way and the **nearest k** documents are retrieved (similarity search, the basis of RAG).
  - Real models use about **1,024 dimensions**, and the axes are unlabelled and emergent (a black box).
  - Any text maps to a fixed-length vector.
  - Similarity is usually **cosine similarity** (direction, from −1 opposite through 0 unrelated to 1 identical).
- 4D link: **Delegation**. Knowing where the model is well-stocked vs. thin tells you when to hand off, when to supply context, and when to go elsewhere.

**Questions**
- L1: What is a knowledge cutoff?
- L2: Which kinds of topics sit in the capability zone of the Knowledge property, and which at the limitation end? Name two characteristic knowledge failures.
- L2: How does similarity search with embeddings differ from keyword search?
- L3: A Danish accounting firm asks an AI about a tax rule that changed last month. What can go wrong, and how would you set the task up instead?

---

## 30. Property: Working Memory [coursera/08_working_memory, coursera/09_working_memory_try_it_out, 04_context_windows, 16_memory]

**Key points**
- Everything the AI attends to lives in a **fixed-size context window**; it can't attend to anything outside it.
- Unlike the other properties this one has a **cliff, not a gradient**: things work until they don't, and **silent truncation** is the failure mode, often without warning.
- **Capability zone:** material fits comfortably, the session is current, you supply relevant context ("**context is leverage**": style guides and samples apply immediately).
- **Limitation zone:** very long documents or conversations, expecting continuity across sessions, critical info buried in the middle. A 50-page contract → *check details*.
- Failures:
  - hard length limits
  - **lost in the middle**
  - **no persistent memory by default**: each session starts from zero
  - **no learning from you**: corrections change only the context, not the model
- **Lost in the middle:** like the human **serial position effect** (primacy and recency), LLMs recall the start and end of a long context best. A 2023 Stanford study found accuracy dropped **by more than 30%** for facts buried in the middle. So **put key instructions at the beginning and repeat them at the end**. **More context ≠ better results**: curate ruthlessly, place strategically, repeat what matters (the core tension of context engineering).
- Fixes:
  - **memory**
  - **compaction / summarization**
  - **projects / workspaces**
  - **skills** (load context only when needed)
  - **larger context windows**
  - multi-agent workflows
- 4D link: Working Memory is what **Description** acts on.

**Questions**
- L1: What does the Working Memory property refer to?
- L2: Why does the course say Working Memory has a "cliff" rather than a gradient? What does "lost in the middle" mean for how you write prompts?
- L2: If you correct an AI's mistake today, will it remember tomorrow in a new chat? Why or why not?
- L3: You need an AI to check a 200-page loan agreement against a 3-page credit policy. How would you structure the context?

---

## 31. Property: Steerability [coursera/10_steerability, coursera/11_steerability_try_it_out, 10_prompt_vs_context_engineering, 19_prompt_injection]

**Key points**
- The model follows instructions **via Next Token Prediction, by continuing a pattern** (fine-tuning taught instruction-following). That makes it very steerable, but it works through **pattern-matching, not understanding**, so there's always a gap between what you meant and what landed.
- **Capability zone:** **short, concrete, verifiable instructions**: format specs, length limits, explicit roles. "Exactly 100 words" → *spot-check*, since counts may drift by a word or two.
- **Limitation zone:** **long reasoning chains, abstract or ambiguous asks, native numerical or logical precision**.
- Failures:
  - **reasoning drift:** small errors compound over long chains
  - **letter over spirit:** the instruction is honoured, the intent missed
  - **brittle arithmetic**
  - **prompt injection:** instructions inside documents can be followed too
- **Letter vs. spirit example:** "make it shorter" on an email to a skimming executive gives a shorter email, but the sign-off request is still buried. **The fix is to state the goal, not repeat the instruction more forcefully.**
  - "Shorter" really meant surface the ask for a skimmer.
  - "More professional" meant reframe for a different audience.
  - "More detail" meant expand only what drives a decision.
- Fixes:
  - **system prompts / custom instructions** (standing directions that don't dilute)
  - **code execution** (offload math)
  - **visible reasoning** (catch drift at step two)
  - **structured output modes**
  - **checkpoints** in multi-step work
- 4D link: Steerability makes **Description** powerful and also bounds it.

**Questions**
- L1: What does steerability mean in the context of generative AI?
- L2: Explain "letter over spirit" with an example, and how you would fix it.
- L2: What is reasoning drift, and how can a checkpoint help?
- L3: You ask an AI to calculate a 10-step allocation of shared costs across departments. Which steerability limits apply, and how would you set up the task?

---

## 32. When properties collide: diagnosing AI failures [coursera/12_when_properties_collide]

**Key points**
- Most real-world failures are **two properties interacting**. Naming the pair points to the fix.
- In one line each: Next Token Prediction *generates what sounds right*; Knowledge *knows what it was trained on*; Working Memory *attends to what's nearby*; Steerability *follows the loudest instruction*.
- The six collisions:
  - **Next Token Prediction + Knowledge → hallucinated citations:** citation-shaped text over a knowledge gap. *Fix:* verify specifics, use source grounding.
  - **Working Memory + Steerability → long-conversation drift:** early constraints fade and later messages overwrite them. *Fix:* re-supply critical context, or start fresh with the essentials up front.
  - **Next Token Prediction + Steerability → confidently wrong reasoning:** fluent step-by-step logic with compounding errors. *Fix:* visible reasoning, code execution.
  - **Next Token Prediction + Working Memory → context-poisoned generation:** builds fluently on bad context. *Fix:* curate the context.
  - **Knowledge + Steerability → agreeable bad premises:** the model follows your wrong framing. *Fix:* invite pushback ("tell me if my assumption is wrong").
  - **Knowledge + Working Memory → stale context vs. trained knowledge:** the model blends a document with its training. *Fix:* say which source takes priority.
- Diagnosing which kind of wrong you're looking at is **Discernment** applied.

**Questions**
- L1: According to the course, why do most real-world AI failures happen?
- L2: Which two properties collide in a "hallucinated citation", and what is the fix?
- L3: After a two-hour chat, an AI starts ignoring the formatting rules you set at the start, and when you insist that a wrong revenue figure is right, it agrees. Diagnose both failures with the property pairs and give a fix for each.

---

## Cross-cutting L3 questions (the hardest level)

Use these to finish an interview strong. Each combines several concepts.

1. A company wants an internal chatbot that answers employee questions about HR policy. Which combination of RAG, fine-tuning, prompt engineering and a vector database would you use, and how would you evaluate whether it gives correct answers? *(RAG, vector DB, context engineering, LLM-as-judge, benchmarks)*
2. Should an AI agent be allowed to approve supplier payments? Design the process. *(deterministic vs probabilistic, guardrails, human in the loop, prompt injection, explainability)*
3. Your manager says: "We'll just use the biggest context window and the strongest reasoning model, and the AI won't make mistakes." Respond. *(context window limits, cost/latency, hallucination, Swiss cheese)*
4. Explain to a non-technical board how ChatGPT goes from raw internet text to a helpful assistant, and what that means for how much they should trust it. *(pre-training, SFT, RL, hallucination)*
5. Compare MCP, RAG, skills and fine-tuning as ways to give an agent knowledge. Which would you use for (a) live CRM data, (b) the company's month-end closing procedure, (c) the latest policy documents? *(MCP → a, skills → b, RAG → c)*
6. Using the four properties (Next Token Prediction, Knowledge, Working Memory, Steerability), explain where an AI assistant is safe and where it is risky for an accounts-payable team, and which product features or habits reduce each risk. *(Capabilities & Limitations framework, calibrated trust, RAG, code execution, human in the loop)*
