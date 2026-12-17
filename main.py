"""Kitchen Candle: An Inspired-by Mahogany Teakwood Recipe.

Writes one DIY scented candle recipe, at most 1000 characters, to
/output/entry.txt. The blend is an original inspired-by mix built
only from the public notes: rich mahogany, black teakwood, dark
oak and frosted lavender. The fragrance oils total 16 g against
200 g of wax, an 8 percent load a first-timer can weigh on a
kitchen scale, and the steps name real temperatures for melting,
adding fragrance and pouring so the candle sets smooth.
"""

import os

ENTRY = """KITCHEN CANDLE (original inspired-by blend, not the brand formula)
Makes one 240 ml jar candle. You need a kitchen scale and thermometer.
WAX: 200 g soy-coconut container wax.
FRAGRANCE (16 g total, 8% load): mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g. The woods carry it; the lavender is just the frost on top, so do not raise it or the candle turns soapy.
WICK: one CD-14 cotton wick, stuck to the jar centre with a wick sticker, held straight with a clothespin.
STEPS: 1) Melt the wax in a jug standing in simmering water to 75C. 2) Take it off the heat, cool to 60C, add all 16 g fragrance and stir slowly for 2 minutes. 3) Pour at 55C in one slow stream. 4) Leave untouched 24 hours, then cure 10-14 days before the first burn; the woods need the wait.
SAFETY: trim the wick to 5 mm before every burn, first burn until the melt pool reaches the edge, at most 4 hours, never unattended, on a heatproof surface."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
