"""Label an email from a small word list."""
from __future__ import annotations
import re

LABELS = {
    "billing": {"refund", "invoice", "payment", "charge"},
    "bug": {"error", "crash", "bug", "broken"},
    "sales": {"demo", "pricing", "quote", "trial"},
}

def classify(message: str) -> dict:
    words = set(re.findall(r"[a-z0-9]+", message.lower()))
    if not words:
        raise ValueError("message required")
    hits = {label: sorted(words & keys) for label, keys in LABELS.items()}
    fired = {label: keys for label, keys in hits.items() if keys}
    if len(fired) != 1:
        raise ValueError("message needs one clear label")
    label, keys = next(iter(fired.items()))
    return {"label": label, "words": keys}

def main() -> None:
    print(classify("I need a refund on the invoice"))

if __name__ == "__main__":
    main()
