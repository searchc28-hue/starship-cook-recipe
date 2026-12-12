"""Starship Cook entry: a homesick recipe, max 500 chars.

Writes the entry text to /output/entry.txt.
"""

import os

MAX_CHARS = 500
OUTPUT_PATH = "/output/entry.txt"

# Revision 2: specific substitutions and the sick-day memory carry
# the homesickness; the porthole/kitchen-window pairing lands it.
ENTRY = (
    "Mom's Tomato-Egg Noodles, Ship Version\n"
    "Ingredients: 1 pack ration noodles; 2 powdered eggs; 1 tomato-paste "
    "tube; sugar stolen from tea; water recycled 400 times that still "
    "remembers rain.\n"
    "1. Boil noodles soft, the way she did when I was sick.\n"
    "2. Stir eggs into tomato until it turns sunset-orange.\n"
    "3. Add sugar. Too much. She always said grief needs sweetness.\n"
    "Eat facing a porthole. It almost tastes like the kitchen window. "
    "Almost is dinner now."
)


def build_entry() -> str:
    """Return the final recipe, validated against the bounty gate."""
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY, "no leading/trailing whitespace"
    assert "Ingredients:" in ENTRY and "1." in ENTRY, "must read as a recipe"
    return ENTRY


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    write_entry()
