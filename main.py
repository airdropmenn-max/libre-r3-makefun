import os

ENTRY = """Original Libre-inspired kitchen perfume, 30 ml spray bottle: 20.00 g, 20% oils, 80% perfumer's alcohol (not vodka).
Top (sparkling lavender-citrus): lavender 0.60, mandarin 0.40, petitgrain 0.25, blackcurrant 0.15 g.
Heart (radiant white flowers): orange blossom 0.65, lavender 0.50, jasmine 0.30 g.
Base (warm vanilla skin): musk 0.50, vanilla 0.40, cedar 0.15, ambergris 0.10 g.
Oils 4.00 g; alcohol 16.00 g.
Tare a glass on a 0.01 g scale; weigh base + heart, rest 10 min, stir in top, add alcohol slowly, swirl.
Macerate 14 days cool/dark, away from flame; sniff paper day 7, shake every few days. Chill 2 hours, filter if cloudy, bottle, label date. Paper first: lavender over orange blossom, drying to vanilla-musk.
Patch test: one drop inside elbow, wait 24 hours, stop if it itches/reddens."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
