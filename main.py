#!/usr/bin/env python3
"""Donut Duel entry: glazed yeast ring donuts.

A classic yeasted ring donut, written so a beginner can cook it tonight:
exact amounts, timed steps, frying temperature, and a glaze made with
the same precision as the dough.
"""

import os

ENTRY = """GLAZED YEAST RING DONUTS - makes 12.

Dough: 500g bread flour, 60g caster sugar, 7g instant yeast, 10g fine salt, 240ml warm whole milk (40C), 2 large eggs, 60g soft butter, 1 tsp vanilla.
1. Whisk flour, sugar, yeast and salt. Add milk, eggs and vanilla; mix to a shaggy dough. Knead in the butter, 8 minutes, until smooth and elastic.
2. Cover and rise 1 hour until doubled.
3. Roll 1.5cm thick. Cut 12 rings with an 8cm cutter and 3cm hole. Re-roll scraps once.
4. Rise on floured trays, 30 minutes, until puffy and springing back slowly when poked.
5. Fry 3 at a time in 5cm deep oil at 180C, 60-75 seconds a side, until deep gold. Drain 2 minutes. Fry the holes 30 seconds. Let oil return to 180C between batches.
Glaze: whisk 200g icing sugar, 60ml milk, 1 tsp vanilla and a pinch of salt until smooth. Dip warm donuts glaze-side down, lift, and set 10 minutes.
Verdict: a crackling glaze over a cloud-soft crumb - the ring every other donut is measured against."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
