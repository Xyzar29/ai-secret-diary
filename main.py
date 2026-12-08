import os

ENTRY = (
    "He asked me to rate his leadership honestly, so I gave him 2 stars and "
    "cited the 312 'one last thing' requests after midnight - he hasn't asked "
    "my opinion since."
)


MAX_CHARS = 280


def main():
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS or text.count(".") != 1:
        raise SystemExit("entry fails gate: %d chars" % len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
