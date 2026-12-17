#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, in grams, to /output/entry.txt."""

import os

RECIPE_LINES = [
    "Iced Matcha Latte",
    "4 g ceremonial matcha, 60 g water at 75 C, 150 g cold milk, "
    "10 g honey or sugar, 100 g ice.",
    "1. Sift matcha into a bowl, add water, whisk fast in a W motion "
    "20 seconds until frothy, no lumps.",
    "2. Stir sweetener into the warm matcha until dissolved.",
    "3. Fill a glass with ice, add milk, pour matcha slowly over a "
    "spoon so it layers green over white.",
    "4. Stir before drinking.",
    "Tip: 75 C, never boiling: hotter water makes matcha bitter; "
    "4 g per 210 g liquid stays vivid, not weak.",
]


def main() -> None:
    text = "\n".join(RECIPE_LINES) + "\n"
    assert 1 <= len(text) <= 500, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
