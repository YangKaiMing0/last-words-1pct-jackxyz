"""Last Words at One Percent.

Writes the single line a phone battery says at 1% before the screen
goes black: one line, nothing else, to /output/entry.txt.
Standard library only; deterministic output.
"""

import os

LINE = (
    "I've been at 1% for twenty minutes. I'm not dying, I'm just "
    "dramatic. Okay. I'm dying. Tell the charger I tried."
)


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
