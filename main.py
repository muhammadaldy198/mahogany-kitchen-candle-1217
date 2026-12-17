# Kitchen candle entry: writes the recipe text to entry.txt.
# Amounts are weighed in grams and sum exactly; see NOTES.md.
import os

TEXT = """Mahogany Teakwood inspired-by kitchen candle (original blend, public notes only)
One 240 ml jar, all weighed: 180 g soy-coconut wax; fragrance 18 g (10% of wax) = rich mahogany 6 g + black teakwood 5 g + dark oak 4 g + frosted lavender 3 g; CD-10 cotton wick, 2 g, tabbed and centred. Pour totals 198 g.
1. Melt wax in a bain-marie to 75°C, never direct heat; stir until clear.
2. Off heat at 65°C add all 18 g fragrance; stir slowly 2 minutes so it binds, not pools.
3. At 55-60°C pour in a thin stream, holding back 20 g; tap jar for bubbles, centre wick with a skewer.
4. Cool undisturbed 24 h. Sinkhole or rough top: remelt the held-back 20 g, top up level, cool again.
5. Cure 10 days before burning; soy needs it for throw. Weak scent: next pour 11% (19.8 g), not more lavender - the woods carry this scent, lavender is only frost on top.
Safety: trim wick to 5 mm before every burn, max 4 hours on a heatproof surface, never unattended."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
