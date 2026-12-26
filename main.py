"""Kitchen Perfumery: an original inspired-by Black Opium recipe.

Writes one short recipe (<=1000 characters) to /output/entry.txt.
Pure standard library.
"""

import os

ENTRY = """Midnight Roast, No Sugar (inspired by Black Opium) - 20.00g, 20% parfum

Weigh on a 0.01g scale (cosmetic-grade absolutes/oils):
Black coffee absolute 1.30g
Vanilla absolute 1.00g
Jasmine absolute 0.40g
Orange blossom absolute 0.30g
Pear accord 0.25g
Pink pepper oil 0.15g
Patchouli oil 0.35g
Cedarwood oil 0.25g
Perfumer's alcohol 16.00g

Coffee beats vanilla 13:10, so bitter roast leads and vanilla only rounds
it: deep gourmand, no cafe sweetness. Florals and pear are a lift, not a
bouquet; patchouli and cedar lay the dark floor.

Mix: in a clean glass bottle add patchouli, cedar, vanilla, coffee; swirl.
Add jasmine, orange blossom, pear, pink pepper, then half the alcohol;
swirl clear, add the rest.
Macerate sealed, dark and cool, 4 weeks: shake daily week 1, then weekly.
Filter (coffee filter), bottle, cure 1 more week before wearing.
Patch test: one spray inside elbow, wait 24h; stop if red/itchy. Keep off
broken skin/eyes; flammable. Check supplier IFRA limits before scaling.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
