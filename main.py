"""Donut Duel r2: vanilla-bean custard-filled brioche doughnut, dark chocolate glaze.

Mechanism change: r1 was a classic glazed yeast ring (the whole field is
glazed yeast rings, rank 2306/2675). r2 changes donut family entirely: no hole,
filled, three parts (brioche dough + pastry cream + glaze).

Tournament vs r1 incumbent: r2 wins on distinctiveness (filled vs ring),
completeness (custard + glaze both with exact amounts and times), and beginner
clarity (bean split/scraped, temper by the ladle, coat-a-spoon test, oil depth,
rack drain, clingfilm on the custard surface). Ratios checked: dough 58%
hydration, 2% salt, 16% butter; custard yields ~394g for 12 x 30g fillings;
ganache 2:1 chocolate to cream. Maximize pass 2 added "until puffy" to the
second prove and "cover surface" to the custard chill; pass 3 found nothing
further worth changing.
"""

import os

RECIPE = (
    "Vanilla-bean custard doughnuts with dark chocolate glaze (makes 12). "
    "Brioche dough: 500g bread flour, 60g sugar, 10g salt, 7g instant yeast, "
    "2 eggs + 1 yolk, 180ml warm milk, 80g soft butter, 1 tsp vanilla. "
    "Mix dry, add eggs, milk and vanilla, knead 8 min. "
    "Beat in butter, knead 8 min more until smooth. Prove 1 hr until doubled. "
    "Roll 1.5cm thick, cut 8cm rounds (no hole). Prove 30 min until puffy. "
    "Custard: 250ml milk, 1 vanilla bean, 3 yolks, 50g sugar, 20g cornflour, "
    "20g butter. Split the bean, scrape the seeds into the milk, heat until "
    "steaming. Whisk yolks, sugar and cornflour, temper with a ladle of hot "
    "milk, return to the pan, stir 2 min until it coats a spoon. "
    "Stir in butter, cover surface, chill 1 hr. "
    "Fry in 5cm oil at 175C, 90 seconds a side, until deep gold. "
    "Drain 2 min on a rack, pipe 30g custard into the middle of each doughnut. "
    "Glaze: melt 120g dark chocolate in 60ml hot cream, rest 2 min, stir smooth. "
    "Dip tops, sprinkle flaky salt. Eat within 4 hours."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote {len(RECIPE)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
