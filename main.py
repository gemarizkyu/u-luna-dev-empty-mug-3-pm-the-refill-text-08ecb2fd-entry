"""Empty Mug, 3 PM: The Refill Text.

Writes one short text message, sent by an empty desk coffee mug at
3 PM and begging its owner for an afternoon refill, to
/output/entry.txt. The gate accepts UTF-8 text of 1 to 159
characters, so the message below stays comfortably inside that cap.
"""

import os

MESSAGE = (
    "3 PM check-in: I'm hollow, you're at 4% and running on spite. "
    "Refill me and we'll both pretend this spreadsheet makes sense."
)


def main() -> None:
    # The gate caps the text at 159 characters; fail loudly if a
    # future edit ever pushes the mug's plea past that limit.
    assert 1 <= len(MESSAGE) <= 159, len(MESSAGE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
