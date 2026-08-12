from __future__ import annotations

import time
from typing import Any

from anthropic import Anthropic
from anthropic.types import Message

import db


# Prices per 1M tokens: model -> (input, output). No other models exist.
PRICES: dict[str, tuple[float, float]] = {
    "claude-haiku-4-5-20251001": (1.0, 5.0),
    "claude-sonnet-5": (2.0, 10.0),
    "claude-opus-5": (5.0, 25.0),
}

# Cache tokens are priced off the input price: writing costs more, reading less.
CACHE_WRITE_MULTIPLIER = 1.25
CACHE_READ_MULTIPLIER = 0.10
TOKENS_PER_PRICE_UNIT = 1_000_000

client = Anthropic()

# Idempotent, so the very first call() never fails on a missing table.
db.init_db()


def cost_usd(
    model: str,
    input_tokens: int,
    cache_write: int,
    cache_read: int,
    output_tokens: int,
) -> float:
    """Cost of a single call in dollars."""
    if model not in PRICES:
        raise ValueError(f"No price is known for model: {model!r}")

    input_price, output_price = PRICES[model]
    return (
        input_tokens * input_price
        + cache_write * input_price * CACHE_WRITE_MULTIPLIER
        + cache_read * input_price * CACHE_READ_MULTIPLIER
        + output_tokens * output_price
    ) / TOKENS_PER_PRICE_UNIT


def call(
    feature: str,
    model: str,
    run_id: str,
    *,
    escalated: bool = False,
    **kwargs: Any,
) -> Message:
    """The only place in the project that talks to the Anthropic API.

    Times the request, prices it, writes one llm_calls row, returns the response
    untouched. Everything in **kwargs goes straight to client.messages.create.
    """
    started = time.perf_counter()
    response = client.messages.create(model=model, **kwargs)
    latency_ms = round((time.perf_counter() - started) * 1000)

    usage = response.usage
    input_tokens = usage.input_tokens
    output_tokens = usage.output_tokens
    # Cache fields may be absent or None depending on the response.
    cache_write = getattr(usage, "cache_creation_input_tokens", 0) or 0
    cache_read = getattr(usage, "cache_read_input_tokens", 0) or 0

    db.insert_call(
        run_id=run_id,
        feature=feature,
        model=model,
        input_tokens=input_tokens,
        cache_write=cache_write,
        cache_read=cache_read,
        output_tokens=output_tokens,
        latency_ms=latency_ms,
        cost_usd=cost_usd(
            model=model,
            input_tokens=input_tokens,
            cache_write=cache_write,
            cache_read=cache_read,
            output_tokens=output_tokens,
        ),
        escalated=escalated,
    )
    return response
