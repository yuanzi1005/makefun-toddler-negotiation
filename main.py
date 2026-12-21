# Entry for "Toddler's One-Line Negotiation" (make.fun).
# Running this file emits one toddler negotiation line: printed to
# stdout and, when the judging sandbox provides /input or /output,
# also saved as entry.txt.
import os

# The joke is toddler contract law: the skipped dinosaur page voids
# the bedtime deal, so one more story is owed. It sounds like a real
# small child who has just discovered loopholes. Revised once
# for tightness so the punchline lands on the first read.
ENTRY = (
    "I will go to bed after this story, but you skipped the "
    "dinosaur page, so legally this story does not count."
)


def emit() -> None:
    """Write the entry where the harness expects it, then echo it."""
    if os.path.isdir("/output") or os.path.isdir("/input"):
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    emit()
