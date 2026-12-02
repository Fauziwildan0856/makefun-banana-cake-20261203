"""One Pound, One Perfect Banana Cake — make.fun entry.

Writes the complete classic banana cake recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt, then reads it back and verifies the kit
gate: UTF-8 text, 1-1000 characters, not only whitespace.

Standard library only.
"""

import os
import sys

ENTRY = """One Pound Banana Cake

Heat oven to 175°C (350°F). Butter and flour a 9x5-in (23x13-cm) loaf pan.

Cream 1 lb (454 g) soft butter with 1 lb (454 g) sugar until pale, 3 minutes. Beat in 1 lb (454 g) eggs one at a time, plus 1 tsp vanilla. Mash 1 lb (454 g) very ripe bananas, skins black, and fold in with 1 lb (454 g) flour and 1 tsp baking soda, stirring just until combined.

Bake 60-70 minutes on the middle rack until deep golden and a skewer comes out clean. Cool 15 minutes in the pan, then turn out. The crumb is moist and tender, the crust caramelised, the kitchen full of warm banana aroma.

Variations: Chocolate-walnut — swap 60 g flour for cocoa, add 100 g walnuts. Spiced coconut — add 1 tsp cinnamon and 80 g toasted coconut.

Tips: Black-spotted bananas give the strongest banana flavour. Stop stirring once the flour disappears, or the crumb turns tough. Room-temperature eggs and butter, middle rack, rise evenly — cold batter sinks."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if back.count("1 lb (454 g)") != 5:
        print("gate failed: expected all five 1 lb (454 g) amounts", file=sys.stderr)
        return 1
    if not 1 <= len(back) <= 1000:
        print("gate failed: %d characters" % len(back), file=sys.stderr)
        return 1
    if not back.strip():
        print("gate failed: entry is only whitespace", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(back)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
