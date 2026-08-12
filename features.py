from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from llm import call
from retrieval import retrieve


BASE_DIR = Path(__file__).resolve().parent
SYSTEM_PROMPT = (BASE_DIR / "prompts" / "system.md").read_text(encoding="utf-8")
MODEL = "claude-opus-5"

# Opus 5 emits a thinking block by default. With the tight max_tokens these
# features are specified with, thinking eats the entire budget and the response
# comes back without any text at all. Keep it off so the budgets mean what they say.
THINKING_OFF = {"type": "disabled"}

CATEGORIES = (
    "billing",
    "refunds_and_cancellations",
    "integrations",
    "access_and_sso",
    "exports_and_reports",
    "mobile_app",
    "security_and_data",
    "time_tracking_and_team_management",
)


def _response_text(response: Any) -> str:
    return "".join(getattr(block, "text", "") for block in response.content).strip()


def answer(question: str, history: list[dict[str, Any]], run_id: str) -> str:
    chunks = retrieve(question, k=20)
    knowledge_base = "\n\n".join(
        f"[{chunk.id}]\n{chunk.text}" for chunk in chunks
    )
    messages = [
        *history,
        {
            "role": "user",
            "content": (
                "Use the following knowledge-base context to answer the question.\n\n"
                f"{knowledge_base}\n\n"
                f"Question:\n{question}"
            ),
        },
    ]

    response = call(
        feature="answer",
        model=MODEL,
        run_id=run_id,
        thinking=THINKING_OFF,
        max_tokens=800,
        system=SYSTEM_PROMPT,
        messages=messages,
    )
    return _response_text(response)


def classify(text: str, run_id: str) -> str:
    category_list = "\n".join(f"- {category}" for category in CATEGORIES)
    response = call(
        feature="classify",
        model=MODEL,
        run_id=run_id,
        thinking=THINKING_OFF,
        max_tokens=20,
        messages=[
            {
                "role": "user",
                "content": (
                    "Classify the support request into exactly one category from this list. "
                    "Return only the category name.\n\n"
                    f"{category_list}\n\n"
                    f"Support request:\n{text}"
                ),
            }
        ],
    )
    category = _response_text(response).lower()
    if category not in CATEGORIES:
        raise ValueError(f"Unexpected category returned by the model: {category!r}")
    return category


def title(text: str, run_id: str) -> str:
    response = call(
        feature="title",
        model=MODEL,
        run_id=run_id,
        thinking=THINKING_OFF,
        max_tokens=30,
        messages=[
            {
                "role": "user",
                "content": (
                    "Write a clear support-ticket title of no more than 8 words. "
                    "Return only the title.\n\n"
                    f"Support request:\n{text}"
                ),
            }
        ],
    )
    words = _response_text(response).split()
    return " ".join(words[:8])


def moderate(text: str, run_id: str) -> bool:
    response = call(
        feature="moderate",
        model=MODEL,
        run_id=run_id,
        thinking=THINKING_OFF,
        max_tokens=10,
        messages=[
            {
                "role": "user",
                "content": (
                    "Does this text contain toxic, abusive, threatening, or hateful content? "
                    "Return only true or false.\n\n"
                    f"Text:\n{text}"
                ),
            }
        ],
    )
    result = _response_text(response).lower()
    if result == "true":
        return True
    if result == "false":
        return False
    raise ValueError(f"Unexpected moderation result returned by the model: {result!r}")


def digest(conversations: list[Any], run_id: str) -> str:
    full_conversations = json.dumps(conversations, ensure_ascii=False, indent=2)
    response = call(
        feature="digest",
        model=MODEL,
        run_id=run_id,
        thinking=THINKING_OFF,
        max_tokens=2000,
        messages=[
            {
                "role": "user",
                "content": (
                    "Create a daily support digest from all conversations below. Include "
                    "the main topics, recurring problems, customer sentiment, unresolved "
                    "issues, and actions for the support team.\n\n"
                    f"Complete conversations:\n{full_conversations}"
                ),
            }
        ],
    )
    return _response_text(response)
