"""Download the YouTube transcripts for the interview knowledge base.

Run from the project root:  python tools/get_transcripts.py
Writes one Markdown file per video to knowledge/transcripts/.
Videos already downloaded are skipped, so the script can be re-run.
"""

import pathlib
import sys
import time

from youtube_transcript_api import YouTubeTranscriptApi

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "knowledge" / "transcripts"

# (file name, concept, video title, YouTube id)
VIDEOS = [
    ("00_karpathy_intro_to_llms", "Deep dive into LLMs (Karpathy)", "Deep Dive into LLMs like ChatGPT", "7xTGNNLPyMI"),
    ("01_how_llms_work", "How LLMs work", "How Large Language Models Work", "5sLYAQS9sWQ"),
    ("02_ai_ml_dl_genai", "AI, machine learning and generative AI", "AI, Machine Learning, Deep Learning and Generative AI Explained", "qYNweeDHiyU"),
    ("03_transformers", "Transformers", "What are Transformers?", "ZXiruGOCn9s"),
    ("04_context_windows", "Context windows", "What is a Context Window? Unlocking LLM Secrets", "-QVoIxEpFkM"),
    ("05_hallucinations", "Hallucinations", "Why Large Language Models Hallucinate", "cfqtFvWOfg0"),
    ("06_probabilistic_vs_deterministic", "Probabilistic versus deterministic outcomes", "AI Agents vs Business Rules: Which Should Make Decisions?", "i1ZmNUbRGD4"),
    ("07_embeddings", "Embeddings", "What are Word Embeddings?", "wgfSDrqYMJ4"),
    ("08_vector_databases", "Vector databases", "What is a Vector Database?", "t9IDoenf-lo"),
    ("09_rag", "Retrieval-augmented generation (RAG)", "What is Retrieval-Augmented Generation?", "T-D1OfcDW1M"),
    ("10_prompt_vs_context_engineering", "Prompt versus context engineering", "Context Engineering vs. Prompt Engineering", "vD0E3EUb8-8"),
    ("11_tool_calling", "Tool calling", "What is Tool Calling? Connecting LLMs to Your Data", "h8gMhXYAv1k"),
    ("12_mcp_vs_api", "MCP and APIs", "MCP vs API: Simplifying AI Agent Integration with External Data", "7j1t3UZA1TY"),
    ("13_ai_agents", "AI agents", "What are AI Agents?", "F8NKVhkZZWI"),
    ("14_business_workflows", "Business workflows", "Building AI Agents for Real-World Problems & Workflows", "4Vg2aVtrX8k"),
    ("15_agent_skills", "Agent skills", "What AI Agent Skills Are and How They Work", "Lg-meK5IU8Q"),
    ("16_memory", "Memory", "The Four Types of Memory Every AI Agent Needs", "BacJ6sEhqMo"),
    ("17_reasoning_models", "Reasoning models", "What Are Large Reasoning Models?", "enLbj0igyx4"),
    ("18_ai_stack", "Complete AI systems", "What Is an AI Stack?", "RRKwmeyIc24"),
    ("19_prompt_injection", "Prompt injection", "What Is a Prompt Injection Attack?", "jrHRe9lSqqA"),
    ("20_benchmarks", "Benchmarks", "What are Large Language Model Benchmarks?", "kDY4TodQwbg"),
    ("21_llm_as_judge", "Evaluating AI outputs", "LLM as a Judge: Scaling AI Evaluation Strategies", "trfUBIDeI1Y"),
    ("22_explainable_ai", "Explainability", "What is Explainable AI?", "jFHPEQi55Ko"),
    ("23_synthetic_data", "Synthetic data", "What is Synthetic Data?", "HIusawrGBN4"),
    ("24_selecting_use_cases", "Selecting business applications", "Select the right AI use case for your business", "C1ecR-sIE1A"),
]


def to_paragraphs(snippets, chars=900):
    """Join caption snippets into readable paragraphs of roughly `chars` characters."""
    paras, current = [], ""
    for s in snippets:
        text = s.text.replace("\n", " ").strip()
        if not text:
            continue
        current = f"{current} {text}".strip()
        if len(current) >= chars and current.endswith((".", "?", "!")):
            paras.append(current)
            current = ""
    if current:
        paras.append(current)
    return "\n\n".join(paras)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    api = YouTubeTranscriptApi()
    failed = []
    for name, concept, title, vid in VIDEOS:
        path = OUT / f"{name}.md"
        if path.exists():
            print(f"skip  {name}")
            continue
        try:
            fetched = api.fetch(vid, languages=["en", "en-US", "en-GB"])
        except Exception as exc:  # noqa: BLE001 - report and continue
            print(f"FAIL  {name}: {type(exc).__name__}")
            failed.append(name)
            continue
        body = to_paragraphs(fetched.snippets)
        path.write_text(
            f"# {title}\n\n"
            f"- Concept: {concept}\n"
            f"- Source: https://www.youtube.com/watch?v={vid}\n\n"
            f"{body}\n",
            encoding="utf-8",
        )
        print(f"ok    {name} ({len(body):,} chars)")
        time.sleep(1.5)
    if failed:
        print("\nFailed:", ", ".join(failed))
        sys.exit(1)


if __name__ == "__main__":
    main()
