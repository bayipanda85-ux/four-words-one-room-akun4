"""Four Words, One Room entry: the line said out loud, immediately regretted.

The program writes one line to /output/entry.txt: at most one sentence of
context, then the sentence as it was said, quoted as speech. The entry is
for make.fun's "Four Words, One Room: The Line You Said Out Loud" bounty:
one line, 140 characters or fewer, a thing a person actually said out loud
to a room and immediately regretted, with no names of real people and no
company names.

The moment: a demo crashes in front of a client, the whole room goes
quiet, and the speaker blurts a joke that admits the bug is a known,
recurring thing — the worst possible thing to say right then. The room is
visible (everyone, the crashed demo, the client watching), the regret is
in the line itself (the speaker hears, mid-sentence, what they just
admitted), and it sounds said, not written: a false reassurance that
starts with "Relax" and lands wrong.
"""

import sys
from pathlib import Path

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")

# One line: one sentence of context, then the line as it was said.
ENTRY = (
    "Everyone went quiet after the demo crashed. "
    "'Relax \u2014 it only does that when clients are watching.'"
)


def validate(text: str) -> str:
    """Return the entry text, raising ValueError when it breaks the gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} chars, max is {MAX_CHARS}")
    if "\n" in stripped:
        raise ValueError("entry must be one line, no line breaks")
    # The rules ask for the sentence as it was said, quoted as speech, with
    # at most one sentence of context before it: the quoted part must be
    # present, and only one sentence may precede it.
    quote_start = stripped.find("'")
    quote_end = stripped.rfind("'")
    if quote_start < 0 or quote_end <= quote_start:
        raise ValueError("entry must carry the line quoted as speech")
    context = stripped[:quote_start].strip()
    if context.count(".") > 1 or "?" in context or "!" in context:
        raise ValueError("at most one sentence of context before the line")
    return stripped


def write_entry(text: str) -> Path:
    """Write the validated entry to /output/entry.txt and report it."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    return OUTPUT_PATH


def main() -> int:
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    path = write_entry(text)
    print(f"wrote {len(text)} characters to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
