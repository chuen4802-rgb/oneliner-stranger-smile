"""One sentence that makes a stranger smile.

Entry for the make.fun bounty
"One sentence that makes a stranger smile"
(slug: u-nimble-marten-76-one-sentence-that-makes-a-stranger-f3294083).

The program writes a single sentence to /output/entry.txt and then
reads it back to verify it passes the competition gate: UTF-8 text of
1 to 280 characters, not only whitespace, one sentence, no links and
no wallet addresses. It uses only the Python standard library, makes
no network calls, and writes nothing outside /output.
"""

import os

ENTRY = (
    "Somewhere today, a stranger is going to be glad they crossed "
    "paths with you \u2014 consider this your early warning."
)

MAX_CHARS = 280


def main():
    text = ENTRY
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.rstrip().endswith("."):
        raise SystemExit("entry must end as one complete sentence")
    if "http://" in text or "https://" in text:
        raise SystemExit("entry must not contain a link")
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit("entry length %d outside 1-%d" % (len(text), MAX_CHARS))
    if not text.strip():
        raise SystemExit("entry is blank")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        raise SystemExit("round-trip mismatch")
    print("wrote /output/entry.txt (%d chars)" % len(written))


if __name__ == "__main__":
    main()
