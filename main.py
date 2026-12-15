"""The Fridge Texts at 3AM — one dry, needy, observant text.

The joke is built from three beats a fridge would actually notice:
the hour, the repeat visit with no decision made, and the leftovers
taking it personally. The fridge stays deadpan and lets the chicken
carry the feelings, which is exactly how a 3am kitchen feels.
"""

import os
from pathlib import Path

# First draft of the message, kept as separate beats so each one
# can be tightened without disturbing the others.
OPENING = "3am."
VISIT = "third visit."
CHICKEN = "the leftover chicken thinks it's something it did,"
CLOSING = "and honestly, i'm starting to agree."


def check_message(message: str) -> str:
    """Enforce the gate locally: 1 to 160 characters, never blank.

    Failing loudly here beats writing an entry the sealed scorer
    would mark invalid, and it keeps the length rule in one place
    if the wording is ever retuned.
    """
    if not 1 <= len(message) <= 160:
        raise ValueError(f"message length {len(message)} outside 1..160")
    if "\n" in message or not message.strip():
        raise ValueError("message must be one non-blank line")
    return message


def build_message() -> str:
    """Assemble the single line the fridge sends its owner."""
    beats = [OPENING, VISIT, CHICKEN, CLOSING]
    return check_message(" ".join(beats))


def output_path() -> Path:
    """Write where the grader looks, honouring OUTPUT_DIR if set."""
    directory = Path(os.environ.get("OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def main() -> None:
    message = build_message()
    path = output_path()
    # One line, UTF-8, no trailing decoration. Deterministic:
    # the same text on every run, no clock, no randomness.
    path.write_text(message + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
