"""Entry for make.fun's The One-Sentence Office Joke-Off (program/v1).

Running this program writes the entry joke to /output/entry.txt.
The competition's gate accepts UTF-8 text of 1 to 199 characters,
and an AI judge then compares the jokes two at a time on humor,
originality and clarity.
"""

from pathlib import Path

JOKE = (
    "The coffee machine got a performance review and now only makes "
    "espresso for people with clear action items."
)

OUTPUT = Path("/output/entry.txt")

MAX_CHARS = 199  # the gate accepts 1..199 characters of UTF-8 text


def validate(text: str) -> str:
    """Return the entry text, or fail loudly if it would miss the gate.

    The joke is the deliverable, so guard it here: a future edit to
    JOKE must not be able to silently produce an entry the sealed
    scorer would mark invalid.
    """
    if not text or not text.strip():
        raise SystemExit("entry text is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry text is {len(text)} characters, over {MAX_CHARS}")
    if "\n" in text or text != text.strip():
        raise SystemExit("entry text must be a single line without padding")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence ending in a period")
    return text


def main() -> None:
    text = validate(JOKE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
