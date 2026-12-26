"""Frozen-Butter Kefir pancake, second entry, written as a single line.

The trick here is temperature contrast inside a batter that would
otherwise read as ordinary. Kefir brings acidity, so a small measure
of soda can work beside the baking powder instead of fighting it;
the 5:6 note keeps the two eggs honest against three hundred
millilitres of tangy liquid rather than letting the mixture drift
toward omelette. Resting fifteen minutes while still lumpy lets the
flour hydrate without knocking out the gas that was just made, and
those stubborn lumps finish cooking as tender pockets instead of
raw flour bombs when the pan is kept at a patient medium heat.

Frozen butter is the quiet engine. Grated straight into the batter,
each cold shard waits until the surrounding crumb begins to set,
then melts and steams from within, prising the interior upward in
irregular tall pockets rather than one flat, even rise. Flip only
when the surface bubbles have burst and stay open, because that is
the moment the underside has structure enough to turn without
tearing; sixty seconds on the second side is plenty, since the
steam already did the lifting and extra time would only dry the
edges. Salt is named without a quantity on purpose in a one-line
recipe: a confident pinch seasons the kefir tang without turning a
breakfast pancake into a savoury flatbread.
"""

import os

ENTRY = (
    "Stir 250g flour, 2tsp baking powder, 1/2tsp soda, salt, 300ml kefir, "
    "2 eggs (5:6); rest 15min lumpy, medium pan, flip at burst bubbles, "
    "60sec—grate frozen butter in so it steams tall pockets open."
)


def main() -> None:
    with open(
        os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"),
        "w",
        encoding="utf-8",
    ) as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
