import os

TEXT = """Orange-Rose Veil (Coco Mademoiselle-inspired)

Need: 10 ml glass spray bottle, 8 ml perfumer's alcohol (or 190-proof vodka), funnel, oils below.

Add:
Top: 8 drops bergamot, 6 drops sweet orange
Heart: 7 drops rose, 5 drops jasmine, 3 drops lychee fragrance oil
Base: 3 drops patchouli, 2 drops vetiver, 4 drops vanilla, 3 drops white musk oil

Top up with alcohol, cap, shake 20 seconds. Rest dark 7 days, shaking daily; 14 days is smoother. Test on paper, then 1 wrist spray.

Twist: extra orange + a whisper of lychee keep rose-jasmine bright, not powdery, over warm patchouli-vanilla-musk.

Safety: patch test 24h; avoid eyes/broken skin; stop if irritated. Flammable: keep from flame/heat.
"""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
