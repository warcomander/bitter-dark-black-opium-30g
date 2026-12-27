"""Bitter/Dark: a 30 g Black Opium-inspired kitchen EDP recipe.

Writes one recipe text (<=1000 chars) to /output/entry.txt.
Formula: 20% fragrance oils in perfumer's ethanol; unsweetened black
coffee absolute is 40% of the oils (1.55x the vanilla) so the bitter
roast leads and the vanilla only darkens it. Jasmine and orange
blossom form a restrained heart, pear and pink pepper lift the top,
and patchouli with cedarwood grounds the drydown.
"""
import os

# Bench note: weigh the oils first, then split the ethanol so the
# thick absolutes dissolve before the volatile top notes go in.
ENTRY = (
    "Bitter/Dark — Black Opium-inspired EDP, 30.00 g, 20% oils; "
    "inspired-by only.\n"
    "Weigh (g): unsweetened black coffee absolute 2.42, vanilla "
    "absolute 1.56, jasmine 0.45, orange blossom 0.34, pear accord "
    "0.27, pink pepper 0.13, patchouli 0.42, cedarwood 0.41; "
    "perfumer's ethanol 24.00. Oils 6.00 g; coffee 40% of oils, "
    "1.55x vanilla.\n"
    "Balance: coffee black/bitter in front, vanilla dark warmth "
    "under, never sugar/milk; florals restrained heart, pear/pepper "
    "spark, patchouli/cedar dry ground — deep gourmand.\n"
    "Mix: warm coffee/vanilla vials in warm water; dissolve "
    "patchouli, cedar, vanilla in 16 g ethanol; coffee; florals; "
    "pear/pink pepper last; remaining ethanol. No water/glycerin.\n"
    "Macerate 14d dark/cool, shake daily wk 1; day-7 blotter, no "
    "tweak. Filter, cure/rest 7d.\n"
    "Fixes (re-rest 3d): too sweet +0.10 g coffee +0.03 g "
    "patchouli; harsh +0.05 g vanilla +0.03 g cedar; weak remake "
    "22% oils same ratios.\n"
    "IFRA limits apply. Patch-test inner elbow 24-48h; stop if "
    "itchy/red; avoid eyes/flame/broken skin."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
