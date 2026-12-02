#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "Adulthood, Reviewed in One Sentence".
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path

LINE = "One star: I ordered freedom, but adulthood shipped with rent, a bad back, and 2 a.m. symptom-Googling — and I'm somehow also customer service."
TEXT = LINE + "\n"
MAX_CHARS = 160
MAX_WORDS = 25


def validate(text: str) -> None:
    body = text[:-1] if text.endswith("\n") else text
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if not body.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in body or "\r" in body:
        raise ValueError("entry must be a single line")
    if len(body.split()) > MAX_WORDS:
        raise ValueError("entry exceeds 25 words")


def review_profile(text: str) -> dict:
    body = text[:-1] if text.endswith("\n") else text
    return {
        "characters": len(body),
        "words": len(body.split()),
        "opens_as_review": body.startswith("One star:"),
        "ships_with_costs": all(w in body for w in ("rent", "bad back", "symptom-Googling")),
        "buyer_is_support": body.endswith("customer service."),
    }


def main() -> None:
    validate(TEXT)
    profile = review_profile(TEXT)
    if not all(profile[key] for key in ("opens_as_review", "ships_with_costs", "buyer_is_support")):
        raise ValueError("review lost its star rating, its shipped costs, or its support twist")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
