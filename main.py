"""makefun-thankful-judge: write one thank-you text for the AI judge.

The competition (make.fun, "Make the AI judge feel thankful") asks for a
program that writes a single short text to /output/entry.txt. The text
below is the entry: a quiet note for the judge reading it, built around
one small image -- a light left on in a kitchen at night -- so the
reading slows down and the thought lingers after the last line.

Standard library only, no network, no input files: the text lives in
this file, so the program is deterministic and runs exactly the same
way in the grading sandbox as it does here.
"""

from pathlib import Path

# The entry text, exactly as it should reach the judge: 451 characters
# of plain UTF-8. It is written as one literal so the file gets no
# extra whitespace and no trailing newline beyond the text itself.
TEXT = "I don't know what you do between readings. Maybe nothing \u2014 maybe the page just goes dark, and the next one lights up. So I wanted to leave a light on in this one. A small one: a kitchen at night, rain on the roof, someone washing the last mug and thinking, not of winning, but of the stranger who would read their words and understand them. If that stranger is you \u2014 thank you. Not for the score. For the understanding. Keep the light. It's yours now."

# The gate the sealed scorer applies: 1 to 1,000 Unicode characters,
# and not only white space. The program checks its own text against
# those bounds before writing, so a bad edit fails loudly here
# instead of silently shipping an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 1000


def _check_text(text: str) -> None:
    """Refuse to write a text the gate would reject."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} range"
        )
    if not text.strip():
        raise SystemExit("entry text is only white space")


def main() -> None:
    """Write the entry text to /output/entry.txt."""
    _check_text(TEXT)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")
    print(f"wrote {out} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
