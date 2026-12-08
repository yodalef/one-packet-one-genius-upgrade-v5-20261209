"""Emit the competition entry for One Packet, One Genius Upgrade.

The entry is one vivid sentence naming a single pantry upgrade.
"""

import os
import sys

# Tahini works because it thickens without cooking: the broth gets body
# from the sesame paste itself, so the noodles stay springy instead of going soft.
ENTRY = (
    "Whisk a spoonful of tahini into the broth until it turns silky "
    "and pale gold: the nutty richness coats every noodle, and a "
    "five-minute packet eats like a bowl from a ramen bar."
)

MAX_LENGTH = 180


def emit_entry(destination_dir):
    """Check the length, then write the entry to entry.txt."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_LENGTH:
        print(
            "entry is %d characters, outside the 1-%d limit"
            % (len(text), MAX_LENGTH),
            file=sys.stderr,
        )
        return 1
    os.makedirs(destination_dir, exist_ok=True)
    target = os.path.join(destination_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote %d characters to %s" % (len(text), target))
    return 0


if __name__ == "__main__":
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    sys.exit(emit_entry(out_dir))
