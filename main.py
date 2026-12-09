"""Entry for make.fun's "The Funniest Thing Your Phone Would Say" bounty.

The program writes one line, in the phone's own voice, to
/output/entry.txt.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I've seen every 3 a.m. search, every deleted draft, every "
    "'I'm 5 minutes away' you sent from the couch - and you still "
    "tell your best friend your secrets, not me."
)


def main() -> None:
    if "\n" in ENTRY_TEXT:
        raise ValueError("entry must be a single line")
    if len(ENTRY_TEXT) > 200:
        raise ValueError("entry exceeds 200 characters")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
