import os

ENTRY = """Black Opium-inspired kitchen perfume, 20.0g batch (20% oils) for a 30ml spray bottle.
Top (juicy, peppery sparkle): pear fragrance oil 0.40g, pink pepper essential oil 0.25g.
Heart (creamy white flowers): jasmine absolute 0.45g, orange blossom absolute 0.35g.
Base (dark coffee-vanilla warmth): black coffee absolute 1.10g, vanilla oleoresin 0.90g, patchouli essential oil 0.30g, cedarwood essential oil 0.25g.
Oils total 4.00g; add perfumer's alcohol 16.0g; total 20.0g.
Tare a small glass beaker on a kitchen scale. Add base first, then heart, then top; stir 1 minute. Pour in the alcohol slowly, stir again, and funnel into the 30ml bottle. Label with the date. Macerate 2 weeks in a dark cupboard, shaking gently daily; optional chill overnight and paper-filter if cloudy. Black coffee and vanilla co-lead the dry-down, warm and sweet. Keep away from flame. Patch test on inner elbow and wait 24 hours before wearing."""


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
