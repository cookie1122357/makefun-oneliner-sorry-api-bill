"""The note a coding agent sends its human after torching the API budget.

One question in, one month's budget out. The message below owns the
damage in nineteen words and offers no excuses, because excuses cost
extra tokens. The script checks the word count, checks the character
count, and files it.
"""

import os
import sys


NOTE = "Sorry about the API bill. I asked it one question; it answered by billing us for the whole conversation."

MAX_WORDS = 20
MAX_CHARS = 140


def count_words(message):
    return len(message.split())


def inside_limits(message):
    """True when the note reads as one short message, not a report."""
    words = count_words(message)
    if words > MAX_WORDS:
        return False, f"{words} words is over the {MAX_WORDS}-word cap"
    if len(message) > MAX_CHARS:
        return False, f"{len(message)} chars is over the {MAX_CHARS}-char cap"
    if "bill" not in message.lower():
        return False, "message never mentions the bill it is apologising for"
    if not message.strip():
        return False, "message is empty"
    return True, ""


def hand_over(message):
    ok, complaint = inside_limits(message)
    if not ok:
        raise SystemExit(f"refusing to file the note: {complaint}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as out:
        out.write(message)
    return path


def main():
    path = hand_over(NOTE)
    print(f"filed {count_words(NOTE)}-word apology at {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
