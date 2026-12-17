import os

RECIPE = """Libre-inspired kitchen perfume, 30 g bottle; synthetic ambergris/musk substitutes fine.
Top: lavender, mandarin, blackcurrant, petitgrain. Heart: lavender, orange blossom, jasmine. Base: musk, vanilla, cedar, ambergris.
Weigh: perfumer's alcohol 27.00 g; lavender 0.45 g; mandarin 0.30 g; blackcurrant 0.10 g; petitgrain 0.20 g; orange blossom 0.45 g; jasmine 0.30 g; synthetic musk 0.45 g; vanilla 0.30 g; cedar 0.25 g; synthetic ambergris 0.20 g.
1. Add base, heart, then top oils to a glass bottle.
2. Pour in alcohol, cap, swirl until clear.
3. Macerate 14 days in a dark, cool place; shake daily.
4. Rest 2 days, then decant to a spray bottle.
Safety: patch-test inner elbow, wait 24 hours, stop if irritated. Original inspired-by, not proprietary.
"""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
