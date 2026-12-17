# AI Job Interview Simulator

Practice interviews for an entry-level business position involving AI, built
for the *AI in Accounting and Business* course. There are two versions:

1. **Website** (`streamlit_app.py`): a Streamlit app connected to Google Gemini
   through its API. It asks one question, waits for the answer, asks a second
   harder question, waits for the answer, and then gives feedback.
2. **Project version** (`AGENTS.md` + `.claude/skills/ai-interview/SKILL.md`):
   a five-minute interview run by a coding agent (Claude Code, Codex, etc.)
   on your own machine. It asks six questions one at a time, from basic to
   applied, then gives feedback on strengths, knowledge gaps, incorrect answers
   and what to review.

Both versions use the course knowledge base in `knowledge/`.

**Live website:** https://siman22-ai-interview-simulator.streamlit.app/

## Knowledge base

| Path | Contents |
| --- | --- |
| `knowledge/concepts.md` | Key points, common mistakes and graded questions (L1 basic → L3 applied) for the 32 course concepts |
| `knowledge/transcripts/` | Transcripts of Karpathy's *Deep Dive into LLMs like ChatGPT* and the 24 IBM Technology videos |
| `knowledge/coursera/` | The 13 readings of Anthropic Academy's *AI Capabilities and Limitations* (CC BY-NC-SA 4.0) |

Re-download the YouTube transcripts with `python tools/get_transcripts.py`.

## Project version: running an interview

1. Clone this repository and open the folder in Claude Code (or another agent
   that reads `AGENTS.md`).
2. In a chat, type **"Start an interview"**.

`CLAUDE.md` imports `AGENTS.md`, which tells the agent to run the
`ai-interview` skill. Claude Code also finds the skill on its own from its
description. At the end the interview is saved to `transcripts/`.

## Website: setup

```bash
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Add your Gemini key. Either copy `.streamlit/secrets.toml.example` to
`.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your-key-here"
```

or copy `.env.example` to `.env`. Both files are in `.gitignore` and must never
be committed. Then run:

```bash
streamlit run streamlit_app.py
```

### Deploying to Streamlit Community Cloud

1. Push this repository to GitHub.
2. At share.streamlit.io, create a new app pointed at the repository, with
   `streamlit_app.py` as the main file.
3. Open **Advanced settings → Secrets** and paste
   `GEMINI_API_KEY = "your-key-here"`.

The key lives only in the platform's secret settings and is never sent to the
browser. The model can be changed with the `GEMINI_MODEL` environment variable.

## Transcripts

`transcripts/` holds one complete interview from each version.
