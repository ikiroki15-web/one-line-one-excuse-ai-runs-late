"""One Line, One Excuse: The AI Runs Late.

Writes a single short excuse line to /output/entry.txt.

The joke: an AI assistant is famously unable to do anything without
asking for confirmation first. So it is late because it asked *itself*
for permission to leave the house -- and, being an assistant, it is
still politely waiting for the reply. The lateness is caused by the
very behaviour that defines the assistant: permission-seeking.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

# The excuse, built as a list of beats joined into one line.
# Beat one names the lateness; beat two names a cause that only an
# assistant could have -- asking itself for permission and then
# waiting on its own answer.
BEATS = [
    "Sorry I'm late",
    "I asked myself for permission to leave the house",
    "and I'm still waiting for a reply.",
]


def build_excuse() -> str:
    """Join the beats into one crisp line, em dash after the apology."""
    head, *rest = BEATS
    return head + " \u2014 " + " ".join(rest)


def main() -> None:
    line = build_excuse()
    if not line.strip():
        raise SystemExit("excuse must not be blank")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"excuse is {len(line)} chars, over the 140 limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
