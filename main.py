"""One Line: The Fridge at Midnight — the pickle promotion.

Entry for make.fun bounty ``u-gemsen-one-line-the-fridge-at-midnight-e79e7f03``.

One sentence, three escalating beats: an innocent trip for water, an
absurdly thorough audit of the leftovers, and a lone pickle promoted to
dinner. Pure standard library; writes the line to ``/output/entry.txt``.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280

# The turn is bureaucratic: nobody raids anything, they inspect it —
# and the inspection still ends with the saddest possible dinner.
ERRAND = "At midnight I opened the fridge for water,"
AUDIT = "audited every leftover like a tax inspector,"
PAYOFF = "and somehow promoted one lonely pickle to dinner."


def build_entry() -> str:
    """Assemble the one-liner exactly as it will be judged."""
    return " ".join((ERRAND, AUDIT, PAYOFF))


def validate(entry: str) -> None:
    """Fail loudly rather than submit a line the gate would reject."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, gate allows {MAX_CHARS}")
    if "midnight" not in entry or "fridge" not in entry:
        raise ValueError("line must stay on the fridge-at-midnight scene")


def main() -> None:
    entry = build_entry()
    validate(entry)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    print(f"wrote {len(entry)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
