#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe.

Writes one short English recipe (<=800 characters) to /output/entry.txt.
Design notes: whole beans lightly cracked (not ground) keep coffee round
rather than bitter; a split vanilla pod, a little dark brown sugar and a
pinch of salt give creamy caramel depth; one strip of orange peel and a
single cardamom pod lift the blend so neither vanilla nor coffee dominates.
Water is the only carrier: no flammable solvents, room scent only.
"""
import os

TITLE = "Velvet Vanilla-Coffee Room Scent"

INGREDIENTS = (
    "Ingredients: 500ml water; 2 tbsp whole coffee beans, lightly cracked; "
    "1 vanilla pod, split, scraped (pod too); 1 tsp dark brown sugar; "
    "1 orange-peel strip (5cm, no pith); 1 green cardamom pod, crushed; "
    "1/16 tsp fine sea salt."
)

STEP_1 = (
    "1. Dry-toast beans and cardamom in a pan 60 seconds, "
    "until fragrant, never smoking."
)

STEP_2 = (
    "2. Add water, vanilla seeds and pod, sugar, peel and salt; "
    "bring just to a gentle simmer."
)

STEP_3 = (
    "3. Simmer uncovered on lowest heat 20 minutes, adding 100ml hot "
    "water if needed. Pour into a heatproof bowl in the room. Strain, "
    "refrigerate, re-simmer up to 3 days, adding water."
)

SCENT = (
    "Scent: warm espresso softened by creamy vanilla and caramel sugar, "
    "lifted by orange-cardamom - a quiet luxury cafe, never bitter or "
    "sweet-heavy. Room only; never on skin, do not drink."
)


def build_entry() -> str:
    parts = [TITLE, INGREDIENTS, STEP_1, STEP_2, STEP_3, SCENT]
    text = "\n".join(parts) + "\n"
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    return text


def main() -> None:
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(text, end="")
    print(f"[{len(text)} characters]")


if __name__ == "__main__":
    main()
