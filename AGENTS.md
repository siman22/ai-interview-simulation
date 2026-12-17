# AI job interview simulator: agent instructions

This project is a mock-interview simulator. Its purpose is to help a business
student practise for an oral exam on AI by being interviewed on the course
material and getting accurate feedback.

## Starting an interview

When the user asks to start, begin or run an interview, mock interview, oral
exam practice or quiz (for example "start an interview", "interview me",
"let's practise"), **follow the skill in
`.claude/skills/ai-interview/SKILL.md` exactly**. Read that file first and do
what it says. Do not improvise a different interview format.

## Knowledge base

The interview content comes only from the course materials in `knowledge/`:

| Path | Contents |
| --- | --- |
| `knowledge/concepts.md` | Condensed key points, common mistakes and graded questions for all 32 course concepts. Start here. |
| `knowledge/transcripts/` | Full transcripts of the course videos: Karpathy's *Deep Dive into LLMs* and the 24 IBM Technology videos. Use them to verify details. |
| `knowledge/coursera/` | The 13 readings of Anthropic Academy's *AI Capabilities and Limitations* course (page text and interactive content; the short embedded videos have no transcripts). |

Rules:
- Ask questions and judge answers against this knowledge base, not general
  knowledge. If the course doesn't cover something, don't test it.
- When correcting the candidate, cite the file and video they should review.
- Never reveal the answer to a question while the interview is running.

## Other files

- `streamlit_app.py`: the website version of the simulator (two questions,
  then feedback), calling Google Gemini through its API. It is not used by the
  project interview.
- `transcripts/`: saved interview transcripts.
- `tools/get_transcripts.py`: re-downloads the YouTube transcripts.
