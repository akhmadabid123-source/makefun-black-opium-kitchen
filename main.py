"""Black Opium inspired-by kitchen perfume, under 1000 characters."""

import os  # only for creating /output

LINE = (
    "Black Opium, kitchen-weighed (30 g batch): coffee absolute 1.2 g, "
    "vanilla absolute 2.4 g, jasmine absolute 0.9 g, orange blossom "
    "absolute 0.9 g, pear accord 0.6 g, pink pepper oil 0.3 g, "
    "patchouli oil 0.9 g, cedarwood oil 1.2 g, perfumer's alcohol "
    "21.6 g. Weigh absolutes into a glass bottle on a 0.1 g scale, add "
    "oils, then alcohol; cap and shake 30 seconds until clear. Rest "
    "dark and cool 14 days, shaking daily, then cure 7 more days; "
    "coffee and pink pepper sparkle first, vanilla and white flowers "
    "round the heart, patchouli and cedar hold the base. Decant to a "
    "spray bottle. Safety: patch-test inner elbow 24 h, keep from eyes, "
    "flames and children, stop if itching; inspired-by only, not the "
    "original fragrance. If absolutes are neat and sticky, warm the "
    "bottle in your palms and roll it gently; never heat over a flame. "
    "Two sprays last an evening; store upright away from sunlight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
