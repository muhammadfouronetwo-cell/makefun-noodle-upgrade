"""Entry: one packet, one genius noodle upgrade (one sentence, <=160).

The brief asks for the single best upgrade in mouth-watering
words. My pick is one technique with a concrete payoff: toast
the crushed noodles in chili crisp, keep the seasoning for
last, and every strand tastes fried instead of boiled.
"""
from pathlib import Path

ENTRY = (
    "Toast the crushed noodles in chili crisp with a beaten egg and "
    "scallions, then add the seasoning last so every strand tastes "
    "fried, not boiled."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 160


def validate(text: str) -> str:
    """Check the one-sentence, one-line, length-capped brief."""
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    if text != text.strip():
        raise ValueError("entry must not carry padding whitespace")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"noodle-upgrade ready final ({len(final)} chars): {final}")


if __name__ == "__main__":
    main()
