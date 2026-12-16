"""Kitchen Perfumery entry: writes one perfume recipe to /output/entry.txt."""

import os

RECIPE = """Kitchen Bleu (30 g bottle)
Essential oils - Top: distilled lemon oil 0.7 g, mint 0.2 g. Heart: distilled grapefruit oil 1.0 g, ginger 0.4 g. Base: cedarwood 1.0 g, sandalwood 0.8 g, incense 0.4 g. Oils 4.5 g + perfumer's alcohol 25.5 g = 30.0 g.
1. Put alcohol in a clean dark spray bottle.
2. Weigh oils on a 0.1 g kitchen scale; add base, then heart, then top, so citrus and mint go last.
3. Cap and shake 30 seconds.
4. Macerate 14 days in a cool dark cupboard, shaking every 2-3 days; rest 2 days more. Store capped, away from heat/sun.
Bright citrus-mint over dry cedar, soft sandalwood, wisp of incense.
Safety: oils must meet IFRA skin-use limits; patch test first - dab on inner forearm, wait 24 hours; use only if no redness/itching, and keep sprayed skin out of strong sun that day.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
