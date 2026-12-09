"""Madam Moiselle perfume — DIY "inspired by" recipe entry.

Writes one short recipe for a homemade perfume inspired by the public
scent notes of Madam Moiselle to /output/entry.txt. Standard library only.
"""

import os

RECIPE = (
    # Recipe structure (277 chars, gate limit 280):
    # - "Madam Moiselle-style" marks it an original inspired-by recreation,
    #   not the proprietary commercial formula.
    # - One drop-count per public note, grouped in scent order: citrus top
    #   (orange, mandarin, bergamot, orange blossom), floral heart
    #   (Turkish rose, jasmine, ylang ylang, mimosa), warm base
    #   (patchouli, white musk, vanilla, vetiver, tonka, opoponax).
    # - Maceration: 4 weeks, shake daily, chill-filter, rest 48h.
    # - Safety: patch-test first; never apply the oils undiluted.
    "Madam Moiselle-style: 30ml alcohol + 3 orange 2 mandarin 2 bergamot "
    "2 orange blossom 3 Turkish rose 2 jasmine 1 ylang ylang 1 mimosa "
    "2 patchouli 1 white musk 2 vanilla 1 vetiver 1 tonka 1 opoponax. "
    "Macerate 4 wks, shake daily, filter, rest 48h. "
    "Patch-test; never use undiluted."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
