# Hand-in: AI Job Interview Simulator

*AI in Accounting and Business, Assignment 3, Case 4: Simulation*

## Deliverables

| Deliverable | Link |
| --- | --- |
| Website | https://siman22-ai-interview-simulator.streamlit.app/ |
| Repository (project version) | https://github.com/siman22/ai-interview-simulation |
| Transcript, website version | [transcripts/interview_web_2026-12-17_1852.md](https://github.com/siman22/ai-interview-simulation/blob/main/transcripts/interview_web_2026-12-17_1852.md), also included below |
| Transcript, project version | [transcripts/interview_2026-12-17_2012.md](https://github.com/siman22/ai-interview-simulation/blob/main/transcripts/interview_2026-12-17_2012.md), also included below |

## The two versions

### Website version

A Streamlit app (`streamlit_app.py`) deployed on Streamlit Community Cloud and connected to Google Gemini through its API. The API key is stored in Streamlit's secrets and never reaches the browser.

- The interviewer asks **one question and waits for the answer**, then asks **a second, harder question** (a short business scenario) and waits for the answer. Only then does it give **feedback**.
- The two topics are drawn at random from the course concepts, and the condensed knowledge base (`knowledge/concepts.md`) is sent to the model as its system instruction, so questions and feedback are grounded in the course material.
- Feedback covers each question's verdict, strengths, knowledge gaps, incorrect answers, what to review (with the video to watch) and model answers. The transcript can be downloaded.

### Project version

A local interview simulator driven by `AGENTS.md` and a skill (`.claude/skills/ai-interview/SKILL.md`), run by a coding agent such as Claude Code inside the project folder.

- **Launch:** typing **"Start an interview"** in a chat within the project starts the simulation. `AGENTS.md` (imported by `CLAUDE.md`) routes the request to the skill, whose description also triggers it directly.
- **Format:** about **five minutes**, six questions **asked one at a time**, progressing from basic understanding (L1: define) through explanation and comparison (L2) to applied business scenarios (L3). The interviewer gives no feedback during the interview.
- **Feedback:** the interview ends with feedback on **strengths, knowledge gaps and incorrect answers**, plus **recommendations for what to review** that point to the exact source file. The transcript is saved to `transcripts/` automatically.

### Knowledge base

Both versions use the course materials listed in the case, stored in `knowledge/`:

- `knowledge/transcripts/`: transcripts of Karpathy's *Deep Dive into LLMs like ChatGPT* and all 24 IBM Technology videos.
- `knowledge/coursera/`: the 13 readings of Anthropic Academy's *AI Capabilities and Limitations*. The course's short embedded videos have no transcripts, so the files hold the page text, interactive content and key takeaways (CC BY-NC-SA 4.0).
- `knowledge/concepts.md`: a condensed summary of all 32 concepts, with key points, common mistakes and questions at three difficulty levels. The interviewer uses it to ask questions and to judge answers accurately.

---

## Transcript 1: website version

### AI job interview, website version (2026-12-17_1852)

Model: gemini-3.5-flash-lite

**Interviewer (Q1, Transformers):** What is the core idea behind the attention mechanism in a transformer, and why did it give transformers an advantage over recurrent neural networks?

**Candidate:** The core idea behind the **attention mechanism** is that it lets the model weigh how relevant every word in a sequence is to every other word simultaneously, regardless of how far apart they are. This gave transformers a major advantage over recurrent neural networks (RNNs) because they can process all tokens **in parallel** rather than one by one—making training vastly faster and preventing them from "forgetting" context over long passages.

**Interviewer (Q2, AI agents in business workflows):** A mid-size company wants to deploy an AI agent to automatically process supplier invoices and disburse payments directly from their accounting system. Based on the realities of moving agents into production, what critical risks would you flag, and how should the workflow be structured to handle them?

**Candidate:** The critical risks are irreversible financial errors, indirect prompt injection, and over-privileged access that lets a compromised agent drain accounts. To handle them, restrict the agent to reading invoices and drafting payment proposals*using deterministic code for math and PO matching, while requiring human-in-the-loop approval and immutable audit logs before any money is actually moved.

---

#### Feedback

##### Overall
The candidate demonstrated a strong, accurate grasp of both foundational transformer mechanics and practical workflow design for AI agents, answering both questions correctly based on the knowledge base.

##### Question by question
* **Q1 (Transformers, L2): Correct** — The candidate correctly identified that the attention mechanism relates every token to every other token to provide context, and that parallel processing gives transformers an advantage over RNNs.
* **Q2 (AI agents in business workflows, L3): Correct** — The candidate correctly highlighted financial risks, incorporated safe design principles such as deterministic checks and human-in-the-loop approvals, and structured the workflow to keep the agent in an assistive, policy-governed role rather than an autonomous decision-maker.

##### Strengths
* Clearly explained how the attention mechanism processes tokens simultaneously to establish context across a sequence.
* Accurately contrasted parallel transformer processing with the sequential limitation of recurrent neural networks.
* Identified critical real-world production risks such as financial errors and over-privileged execution.
* Proposed a sound workflow structure featuring human oversight, deterministic guardrails, and scoped access.

##### Knowledge gaps
* None. The candidate covered the key points required for both questions from the knowledge base.

##### Incorrect answers
* None.

##### What to review
1. **Transformers and attention mechanisms:** Revisit how encoders, decoders, and parallel processing work in transformers compared to older architectures. Review video: `03_transformers` (and `01_how_llms_work`).
2. **AI agents in business workflows:** Revisit the patterns for successful agent deployment, including multi-system orchestration, policy-governed execution, and exception handling with humans in the loop. Review video: `14_business_workflows`.

##### Model answers
* **Q1 Model Answer:** The attention mechanism allows each token in a sequence to relate to every other token simultaneously, providing context regardless of word order or distance. This gave transformers an advantage over recurrent neural networks because RNNs had to process text one word at a time sequentially. By contrast, transformers process entire sequences in parallel, which vastly speeds up training and avoids the problem of losing context over long passages.
* **Q2 Model Answer:** Moving an agent into production for accounts payable carries high risks, such as financial errors, over-privileged access, and indirect prompt injection hidden inside malicious supplier emails. To address these risks, the agent should act as a coordination layer that extracts data, matches purchase orders, and drafts payment proposals, but it must not have autonomous authority to disburse funds. The workflow should use deterministic code for math, surface exceptions for human review, and require explicit human-in-the-loop approval before any money is moved.

---

## Transcript 2: project version

### Mock interview – 2026-12-17 20:12

Role: entry-level business analyst working with AI tools. Six questions, L1 → L3.

---

**Interviewer:** Welcome, and thanks for coming in. Today's interview is for an entry-level business analyst position where you'll work with AI tools. It takes about five minutes: six questions that get harder as we go, and you'll get feedback at the end.

Let's start.

**Question 1:** What is a context window in a large language model, and what unit is it measured in?

**Candidate:** A **context window** is the maximum amount of text an LLM can "hold in memory" and process at once—including your prompt, conversation history, uploaded documents, and its own generated response. It is measured in **tokens** (chunks of text, where one token is roughly ¾ of a word in English).

**Interviewer:** Thanks.

**Question 2:** What does RAG stand for, and what problem does it solve?

**Candidate:** **RAG** stands for **Retrieval-Augmented Generation**. It solves the problem of LLMs giving outdated, incomplete, or hallucinated answers by letting them search an external, up-to-date knowledge base (like company documents or live data) and pull relevant facts into their prompt *before* generating a response.

**Interviewer:** Okay, let's move on.

**Question 3:** When an LLM uses a tool such as a weather API, what steps happen between the user's question and the final answer, and who actually executes the API call?

**Candidate:** When an LLM uses a tool like a weather API, the host application (or orchestration layer) actually executes the API call—the LLM never connects to the internet or runs code itself. Instead, the process happens in a quick back-and-forth loop:

1. Tool Selection: The LLM receives the user's question along with descriptions of available tools, decides it needs the weather API, and outputs a structured request (like JSON) with the required parameters (e.g., `location: "Odense"`).
2. Execution: The host application intercepts that request, actually calls the weather API, and receives the raw data back.
3. Final Answer: The application feeds that API data back into the LLM, which reads the result and writes a natural-language answer for the user.

**Interviewer:** Thanks.

**Question 4:** Fine-tuning a model on human preferences leaves certain "fingerprints" on how an AI assistant behaves. Name two of them and explain where they come from.

**Candidate:** Fine-tuning a model on human preferences—such as RLHF (Reinforcement Learning from Human Feedback)—leaves distinct behavioral "fingerprints" because the AI optimizes for what human evaluators tend to reward rather than purely objective truth. Two common ones are:

1. Verbosity and Over-Politeness: Assistants often write longer, heavily structured answers filled with polite disclaimers and bullet points. This comes from human raters tending to score detailed, neatly formatted, and agreeable responses higher than blunt or brief ones during preference ranking.
2. Sycophancy (Excessive Agreeableness) and Hedging: Assistants often validate the user's opinions—even when the user is wrong—and add cautious caveats to controversial topics. This happens because reward models learn patterns from human feedback where affirming or non-confrontational answers are consistently rated as more "helpful" and "harmless".

**Interviewer:** Okay, let's move on to two scenario questions.

**Question 5:** Your company lets an AI agent read incoming supplier emails and pay the matching invoices automatically. How could an indirect prompt injection attack work here, and what controls would you put in place?

**Candidate:** An attacker could hide malicious instructions inside an email or invoice PDF (e.g., white text on a white background), tricking the agent into treating them as legitimate commands to change the vendor's bank account or bypass checks. To stop this, restrict the agent to **reading emails and drafting payment proposals**, use **deterministic code** to verify totals and pre-approved bank details, and require **human approval** before any money is actually sent.

**Interviewer:** Thanks. Last question.

**Question 6:** The CFO wants to buy "a ChatGPT" to forecast next quarter's sales. What would you recommend, and why?

**Candidate:** I would recommend **not** using a general-purpose LLM like ChatGPT as the core engine to forecast sales, and instead using a **dedicated statistical or machine learning forecasting model** (like SARIMAX, XGBoost, or a time-series foundation model such as TimesFM or Chronos). General-purpose LLMs are built to predict language tokens rather than continuous numerical series, so they lack numerical consistency, struggle with seasonality, and are notoriously sensitive to minor formatting or naming changes in tabular data. Use the LLM only as an **assistant layer** on top—to write the forecasting code, explain the results in plain English for executives, or summarize qualitative market risks.

---

#### Interview feedback

**Overall:** A strong interview: every answer was correct and the scenario answers showed real judgment, not just definitions. You're close to exam-ready; the main gains now are tying your answers to the course's own frameworks and vocabulary, and being able to say the Q3 and Q4 answers in your own words, since at the exam you can't paste them in.

##### Question by question
| # | Topic | Level | Verdict |
|---|-------|-------|---------|
| 1 | Context windows and tokens | L1 | Correct |
| 2 | Retrieval-augmented generation (RAG) | L1 | Correct |
| 3 | Tool calling | L2 | Correct |
| 4 | Training fingerprints | L2 | Correct |
| 5 | Prompt injection | L3 | Correct |
| 6 | Selecting AI use cases | L3 | Correct |

##### Strengths
- **Q3:** you nailed the key point the course tests: "the LLM never connects to the internet or runs code itself"; it outputs a structured request and the application executes it.
- **Q5:** very good control design. "Reading emails and drafting payment proposals" is least privilege, "deterministic code to verify totals and pre-approved bank details" is a deterministic guardrail, and human approval before money moves is human in the loop. Your white-text-in-a-PDF example shows you understand that indirect injection hides in *data the model reads*.
- **Q6:** you correctly refused GenAI as the forecasting engine and gave a sensible role to the LLM on top, exactly the "GenAI is not always the right play" message.
- **Q1:** you listed what fills the context window (prompt, history, documents, the model's own response), which is beyond what an L1 question needs.

##### Knowledge gaps
- **Q6, use-case selection:** the course's answer rests on the **four considerations: needs, capabilities, integration, skills**, and on **TCO and ROI** ("tech to problem and problem to tech"). You argued from technical properties instead. Name the framework at the exam.
- **Q4, fingerprints:** the course names four: **sycophancy, verbosity, over-caution, and loose confidence calibration** (stated confidence doesn't match actual reliability). You covered the first three, but missed calibration, which is the one most relevant to business risk.
- **Q5, why LLMs are vulnerable:** you didn't give the root cause: in traditional software **code and input are separate**, while in an LLM **instructions and data are mixed in the same text**. That's the "why" an examiner will probe.
- **Q2, RAG details:** worth adding the **three-part prompt** (instruction + retrieved content + question), that RAG **can cite sources** and say "I don't know", and that it does **not** change the model's weights.
- **Q3, tool definitions:** a tool definition has a **name, description and input parameters**; the loop can continue with another tool call; and **embedded tool calling** (a framework that executes and retries calls) makes it more reliable.

##### Incorrect answers
None. Well done.

Two neutral notes: your token rule of thumb (1 token ≈ ¾ word) is a common figure, but the course gives it as **1 English word ≈ 1.5 tokens**. SARIMAX, XGBoost, TimesFM and Chronos in Q6 are reasonable but outside the course; at the exam, "classical ML or statistics" is the course's wording.

##### What to review
1. Selecting AI use cases: the four considerations, TCO/ROI, "tech to problem and problem to tech" → `knowledge/transcripts/24_selecting_use_cases.md` (Select the right AI use case for your business)
2. Training fingerprints: all four, especially loose confidence calibration, and the practical tests (open with a wrong assumption, ask for one sentence) → `knowledge/coursera/03_how_ai_gets_its_character.md` (How AI Gets Its Character)
3. Prompt injection: root cause (instructions and input mixed), direct vs indirect, the full list of defences → `knowledge/transcripts/19_prompt_injection.md` (What Is a Prompt Injection Attack?)
4. Tool calling: tool definition parts and embedded vs traditional tool calling → `knowledge/transcripts/11_tool_calling.md` (What is Tool Calling? Connecting LLMs to Your Data)

**Model answer to your weakest question (Q6):** Generative AI isn't always the right tool, and a sales forecast is a classic prediction problem that classical machine learning or statistical models already solve well. I'd start from the problem, not the technology, and check the four considerations: do we actually *need* GenAI here, do we have the right *capabilities* and data, how does it *integrate* with our existing stack, and does the team have the *skills*. An LLM predicts the next token, which gives fluent text but brittle arithmetic, so it shouldn't produce the numbers. I'd recommend a forecasting model for the numbers and, if useful, an LLM on top to explain the results to management, which keeps total cost of ownership down and gives a better ROI.
