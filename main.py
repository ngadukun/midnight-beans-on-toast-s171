"""Midnight Pantry Rescue — one structured recipe card.

Design: a real 12-minute dish from tins and bread alone — smoky
tomato white beans on garlic toast. Every quantity is exact, the
method is numbered for a tired cook, ratios are stated, and the
single pro tip (mash a third of the beans) is the trick that makes
the sauce cling instead of running off the toast.
"""

import os
from pathlib import Path

TITLE = "SMOKY TOMATO BEANS ON GARLIC TOAST (serves 1 hungry human, 12 min)"

INGREDIENTS = [
    "1 tbsp olive oil; 2 garlic cloves, sliced thin",
    "1 tsp smoked paprika; 1/2 tsp chilli flakes; 1/2 tsp sugar",
    "400 g tin chopped tomatoes; 400 g tin cannellini beans, drained",
    "1 tsp red-wine vinegar; 3/4 tsp fine salt; black pepper",
    "2 thick slices bread (about 120 g); 1 extra garlic clove, halved",
]

METHOD = [
    "1. Warm oil on medium 1 min; fry sliced garlic 60-90 sec to pale gold.",
    "2. Stir in paprika, chilli and sugar for 10 sec until brick-red.",
    "3. Add tomatoes, beans, salt; simmer 7-8 min, stirring twice.",
    "4. Mash roughly 1/3 of the beans in the pan; sauce should coat a spoon.",
    "5. Toast bread hard, rub with halved garlic, pile beans on top.",
    "6. Finish with vinegar and pepper; eat at once, standing up.",
]

RATIO = "Ratio that works: 1 tin beans : 1 tin tomatoes : 1 tbsp oil."
TIP = "Pro tip: the mashed third is the sauce — skip it and dinner slides off."

CARD = "\n".join([TITLE, "You need:", *INGREDIENTS, "Method:", *METHOD, RATIO, TIP])


def output_dir() -> Path:
    """Grader sets MAKEFUN_OUTPUT_DIR; fall back to this script's dir."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(env) if env else Path(__file__).resolve().parent


def main() -> None:
    assert 600 <= len(CARD) <= 950, len(CARD)
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(CARD + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
