# SPDX-License-Identifier: MIT
import os

# Golden Clay Mask: clay class. One 100g jar bottle:
# 95g kaolin clay + 5g fragrance (5%, 100 drops).
RECIPE = (
    "Golden Clay Mask, a J'adore-inspired scented clay mask for "
    "one 100g jar bottle: put 95g kaolin clay in a bowl, then "
    "count over it 5g fragrance oils (5%, 100 drops) base first: "
    "musk 10, vanilla 10, cedar 5, blackberry 5; then heart: "
    "jasmine 10, lily-of-the-valley 5, tuberose 5, freesia 5, "
    "rose 10, orchid 5, plum 5, violet 5; then top last: pear "
    "10, melon 5, magnolia 5, peach 5, mandarin 5, bergamot 5. "
    "Whisk until evenly damp, jar it. Rest cool and dark 7 days, "
    "shaking daily; sniff-test day 3, jasmine should bloom first. "
    "Mix 2 spoonfuls with water, paint on cheeks 10 minutes, "
    "rinse, dab wrists too: pear sparkles, jasmine-rose blooms, "
    "musk-vanilla-cedar trails 6-8 hours. Patch test a pinch "
    "rubbed on your inner forearm, wait 24 hours, skip broken "
    "skin, rinse if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
