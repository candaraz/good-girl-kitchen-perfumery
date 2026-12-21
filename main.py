"""Write the Good Girl-inspired kitchen perfume recipe to /output/entry.txt."""

import os

RECIPE = """Good Girl, Inspired - a kitchen perfume (50 g batch)
Only the seven public notes, as fragrance oils/absolutes; perfumer's alcohol is the neutral carrier, not a scent note.
Bright floral heart: tuberose 1.6 g, jasmine sambac 1.4 g.
Coffee and cacao middle: coffee 1.2 g, cacao 1.0 g.
Sweet base: almond 1.8 g, tonka bean 1.6 g, vanilla 1.4 g.
Carrier: perfumer's alcohol 40.0 g. Total 50.0 g (20% scent oils, a normal perfume strength).
1. On a kitchen scale, weigh the alcohol into a clean, dry glass spray bottle.
2. Weigh in the base oils, then the middle, then the heart; cap and swirl for 30 seconds until clear.
3. Label with the date. Macerate (cure) 14 days in a cool, dark cupboard, shaking gently daily for the first week, then rest 3 days. The florals soften; the sweet base rounds out.
Safety: flammable - keep from flames and eyes, never drink it. Patch test first: dab a little inside your elbow, wait 24 hours, and skip it if skin itches, burns or reddens. Keep off broken skin.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
