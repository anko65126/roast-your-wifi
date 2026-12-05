"""One Line, No Mercy: Roast Your Wi-Fi — entry program.

One line, at most 180 characters: a roast of the entrant's own
Wi-Fi network and the way it keeps betraying them. My router
gives full bars to the one chair beside it and nothing to the
kitchen, so I pay for gigabit and eat dinner in the hallway
where the signal lives. The program writes exactly that line
to /output/entry.txt. Pass a path as the first argument to write
somewhere else instead, which is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_LINE = (
    "My router gives full bars to the one chair beside it and nothing "
    "to the kitchen, so I pay for gigabit and eat dinner in the hallway "
    "where the signal lives."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 155 characters, inside the 1-180 character gate. The line is one
# sentence in the first person: the router's favouritism is the setup,
# the hallway dinner is the punchline, and the gigabit bill is the
# receipt for a connection that only exists in one chair.


def build_entry() -> str:
    """Return the entry line, enforcing the character gate."""
    line = ENTRY_LINE
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-180")
    if not line.strip() or "\n" in line:
        raise ValueError("entry must be a single non-blank line")
    return line


def main(argv: list[str]) -> None:
    line = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(line + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise ValueError("round-trip check failed")
    if len(written.rstrip("\n")) != len(line):
        raise ValueError("written length differs from entry length")
    print(f"wrote {target} ({len(line)} chars)")


if __name__ == "__main__":
    main(sys.argv)
