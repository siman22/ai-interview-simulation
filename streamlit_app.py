"""
AI Job Interview Simulator: website version

A short mock interview for an entry-level business role involving AI:
the app asks one question, waits for the answer, asks a second (harder)
question, waits for the answer, and then gives feedback.

Questions and feedback come from Google Gemini through its API, grounded in
the course knowledge base in knowledge/concepts.md. The API key is read from
.streamlit/secrets.toml or a .env file. It is never written into source and
never sent to the browser.
"""

import datetime as dt
import json
import os
import pathlib
import random
import re

import streamlit as st

try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:
    pass

APP_DIR = pathlib.Path(__file__).resolve().parent
KNOWLEDGE_PATH = APP_DIR / "knowledge" / "concepts.md"

st.set_page_config(page_title="AI Job Interview Simulator", page_icon="🎤", layout="centered")


# ---------------------------------------------------------------- secrets


def gemini_secret():
    """Read the key from Streamlit secrets first, then the environment."""
    try:
        key = st.secrets.get("GEMINI_API_KEY")
        if key:
            return key
    except Exception:
        pass
    return os.getenv("GEMINI_API_KEY")


API_KEY = gemini_secret()
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


# ------------------------------------------------------------- knowledge


@st.cache_data
def load_knowledge():
    return KNOWLEDGE_PATH.read_text(encoding="utf-8")


@st.cache_data
def concept_titles():
    """The 25 concept headings, e.g. 'Retrieval-augmented generation (RAG)'."""
    headings = re.findall(r"^## \d+\. (.+)$", load_knowledge(), flags=re.MULTILINE)
    return [re.sub(r"\s*\[.*\]\s*$", "", h) for h in headings]


SYSTEM = """You are a friendly but professional interviewer for an entry-level
business position involving AI. You test the candidate's understanding of AI
using ONLY the course knowledge base below. Never test anything the knowledge
base does not cover, and judge answers against it, not against outside
knowledge. Write in clear, plain English.

=== COURSE KNOWLEDGE BASE ===
{knowledge}
=== END OF KNOWLEDGE BASE ==="""

QUESTION_PROMPT = """Write interview question {number} of 2.

Concept to test: "{concept}"
Difficulty: {level}
{previous}
Rules:
- The text MUST end with an explicit question to the candidate, ending in a
  question mark. A scenario on its own is not a question: after describing
  the situation, ask what the candidate would do, recommend or watch out for,
  and why.
- Ask exactly ONE question, with no sub-questions and no hints at the answer.
  At most three sentences in total, including any scenario.
- It must be answerable from the knowledge base section on this concept.
- Vary the wording from the example questions in the knowledge base.

Example of the expected shape for a scenario question:
"A retailer wants its support chatbot to find past complaints similar to a
new one, even when customers use different words. Which technology would you
recommend for storing and searching the complaints, and why?"

Return JSON with exactly these string keys:
- question: the question text
- level: "L1", "L2" or "L3"
"""

LEVELS = {
    1: "L1 or L2: basic understanding. Ask the candidate to define or explain the concept.",
    2: (
        "L3: harder. Give a short, realistic business scenario (e.g. finance, "
        "accounting, retail) in which the candidate must apply the concept, make "
        "a choice and justify it, or spot a risk."
    ),
}

FEEDBACK_PROMPT = """The interview is over. Here is the transcript:

{transcript}

Give the candidate feedback, judged strictly against the knowledge base. Be
fair: an answer that captures the core idea in different words is correct.
Mark something incorrect only if it states something wrong. Be specific and
honest; no generic praise.

Use exactly this Markdown structure:

### Overall
One or two sentences on the candidate's level of understanding.

### Question by question
For each question: **Q1 (concept, level): Correct / Partly correct / Incorrect / Not answered**, then one or two sentences explaining why.

### Strengths
Bullet points: what the candidate explained well.

### Knowledge gaps
Bullet points: key points from the knowledge base the candidate missed.

### Incorrect answers
Bullet points: what was wrong and the correct explanation from the course. Write "None." if nothing was incorrect.

### What to review
Two to four numbered items: the concept, what specifically to revisit, and the course video to watch (use the video named in the knowledge base section's source tag).

### Model answers
For each question, a strong answer of three to five sentences that the candidate could give at the exam."""


# ----------------------------------------------------------------- Gemini


def gemini(prompt, json_mode=False, max_tokens=800):
    """Call Gemini with the knowledge base as system instruction. Returns (text, error)."""
    if not API_KEY:
        return None, (
            "No Gemini API key is configured. Add GEMINI_API_KEY to "
            ".streamlit/secrets.toml locally, or to the Secrets editor when deployed."
        )
    try:
        from google import genai
        from google.genai import types
    except ImportError:
        return None, "The google-genai package is not installed."

    config = types.GenerateContentConfig(
        system_instruction=SYSTEM.format(knowledge=load_knowledge()),
        max_output_tokens=max_tokens,
        temperature=0.7 if json_mode else 0.3,
    )
    if json_mode:
        config.response_mime_type = "application/json"

    try:
        client = genai.Client(api_key=API_KEY)
        response = client.models.generate_content(model=MODEL, contents=prompt, config=config)
    except Exception as exc:
        return None, f"Could not reach Gemini: {exc}"

    text = (response.text or "").strip()
    if not text:
        return None, "Gemini returned an empty response. Please try again."
    return text, None


def new_question(number):
    """Generate question `number` (1 or 2) on the concept picked for it."""
    s = st.session_state
    previous = ""
    if number == 2:
        previous = (
            f'\nThe first question was about "{s.concepts[0]}". Do not repeat it.\n'
        )
    prompt = QUESTION_PROMPT.format(
        number=number,
        concept=s.concepts[number - 1],
        level=LEVELS[number],
        previous=previous,
    )
    question = None
    for _attempt in range(2):
        text, error = gemini(prompt, json_mode=True, max_tokens=1000)
        if error:
            return None, error
        try:
            question = json.loads(text)["question"].strip()
        except (json.JSONDecodeError, KeyError, TypeError, AttributeError):
            question = None
            continue
        if question.endswith("?"):
            return question, None
        # a scenario without an actual question: ask again, more firmly
        prompt += (
            "\nYour previous attempt did not end with a question to the candidate. "
            "End the text with the question itself, followed by a question mark."
        )
    if question:
        return question, None  # still usable, though not ideal
    return None, "Gemini did not return a readable question. Please try again."


def transcript_text(include_feedback=True):
    s = st.session_state
    lines = []
    for i, (q, a) in enumerate(zip(s.questions, s.answers), start=1):
        lines.append(f"**Interviewer (Q{i}, {s.concepts[i - 1]}):** {q}\n")
        lines.append(f"**Candidate:** {a}\n")
    if len(s.questions) > len(s.answers):
        i = len(s.questions)
        lines.append(f"**Interviewer (Q{i}, {s.concepts[i - 1]}):** {s.questions[-1]}\n")
    if include_feedback and s.feedback:
        lines.append("---\n\n## Feedback\n\n" + s.feedback)
    return "\n".join(lines)


# ------------------------------------------------------------ session state


def reset():
    s = st.session_state
    s.started = False
    # two different concepts: the first tests understanding, the second application
    s.concepts = random.sample(concept_titles(), 2)
    s.questions = []
    s.answers = []
    s.feedback = None
    s.error = None
    s.started_at = None


if "concepts" not in st.session_state:
    reset()

s = st.session_state


# ------------------------------------------------------------------- page

st.title("🎤 AI Job Interview Simulator")
st.caption(
    "Practise for an entry-level business role involving AI. Two questions, "
    "the second harder than the first, then feedback based on the course material."
)

if not API_KEY:
    st.warning(
        "No Gemini API key is configured. Add `GEMINI_API_KEY` to "
        "`.streamlit/secrets.toml` (or the Secrets editor on Streamlit Cloud)."
    )

# --- start screen
if not s.started:
    st.markdown(
        """
        **How it works**
        1. The interviewer asks a question. Type your answer as you would say it.
        2. A second, harder question follows, usually a short business scenario.
        3. You get feedback: what you got right, gaps, mistakes and what to review.

        Answer in your own words. There is no time limit, but at the exam you
        would have roughly a minute per answer.
        """
    )
    if st.button("Start interview", type="primary", disabled=not API_KEY):
        with st.spinner("The interviewer is preparing a question…"):
            question, error = new_question(1)
        if error:
            st.error(error)
        else:
            s.started = True
            s.started_at = dt.datetime.now()
            s.questions.append(question)
            st.rerun()
    st.stop()

# --- conversation so far
with st.chat_message("assistant", avatar="🎤"):
    st.markdown(
        "Hi, and thanks for coming in. I'll ask you two questions about AI, "
        "then give you feedback. Let's begin."
    )

for i, question in enumerate(s.questions):
    with st.chat_message("assistant", avatar="🎤"):
        st.markdown(f"**Question {i + 1} of 2.** {question}")
    if i < len(s.answers):
        with st.chat_message("user"):
            st.markdown(s.answers[i])

if s.error:
    st.error(s.error)

# --- waiting for an answer
if len(s.answers) < len(s.questions):
    answer = st.chat_input("Type your answer…")
    if answer and answer.strip():
        s.answers.append(answer.strip())
        s.error = None
        if len(s.questions) < 2:
            with st.spinner("The interviewer is thinking of the next question…"):
                question, error = new_question(2)
            if error:
                s.answers.pop()  # let the candidate resend once Gemini responds
                s.error = error
            else:
                s.questions.append(question)
        st.rerun()

# --- both answered: retry question 2 if it failed, else give feedback
elif len(s.questions) < 2:
    if st.button("Try loading question 2 again"):
        question, error = new_question(2)
        s.error = error
        if question:
            s.questions.append(question)
        st.rerun()

else:
    if s.feedback is None:
        with st.chat_message("assistant", avatar="🎤"):
            with st.spinner("Thanks, that's all my questions. Preparing your feedback…"):
                text, error = gemini(
                    FEEDBACK_PROMPT.format(transcript=transcript_text(include_feedback=False)),
                    max_tokens=4000,
                )
        if error:
            st.error(error)
            if st.button("Try again"):
                st.rerun()
            st.stop()
        s.feedback = text

    with st.chat_message("assistant", avatar="🎤"):
        st.markdown("Thanks, that's all my questions. Here is your feedback.")
        st.markdown(s.feedback)

    stamp = (s.started_at or dt.datetime.now()).strftime("%Y-%m-%d_%H%M")
    col_dl, col_new = st.columns(2)
    with col_dl:
        st.download_button(
            "Download transcript",
            f"# AI job interview, website version ({stamp})\n\n"
            f"Model: {MODEL}\n\n" + transcript_text(),
            file_name=f"interview_web_{stamp}.md",
            mime="text/markdown",
        )
    with col_new:
        if st.button("New interview", type="primary"):
            reset()
            st.rerun()

st.divider()
st.caption(
    "Built for the AI in Accounting and Business course. Questions and feedback are "
    "generated by an LLM from the course materials. Check anything that looks wrong."
)
