import os

RECIPE = (
    "Honey French Crullers — makes 10. Choux: bring 240ml water, 85g butter, "
    "15g sugar and 3g salt to a rolling boil. Off the heat, dump in 130g plain "
    "flour and stir hard 1 minute until a smooth ball leaves the pan clean. "
    "Cool 5 minutes, then beat in 3 large eggs, one at a time, until the paste "
    "is glossy and falls in slow ribbons. Pipe 8cm rings through a 1cm star tip "
    "onto parchment squares. Heat 5cm neutral oil to 175°C; lower rings in "
    "parchment-side up, peel the paper after 30 seconds, fry 2 minutes per side "
    "until deep gold and the ridges feel crisp. Drain 1 minute. Glaze: whisk "
    "150g icing sugar, 45g honey, 30ml milk and a pinch of salt until pourable. "
    "Dip each warm cruller once, set 10 minutes. Shatter-crisp ridges, hollow "
    "custardy middle, a thin honey shell that cracks."
)


def main():
    assert 1 <= len(RECIPE) <= 1000 and RECIPE.strip() and "\n" not in RECIPE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
