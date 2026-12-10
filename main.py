import os

RECIPE = """Classic Yeast Ring Donuts with Vanilla Glaze (makes 12)

Dough: 500 g bread flour, 7 g instant yeast, 60 g caster sugar, 8 g fine salt, 240 ml warm whole milk (40 C), 50 g soft unsalted butter, 1 large egg plus 1 yolk, 1 tsp vanilla extract.
Glaze: 120 g icing sugar, 2 tbsp milk, 1/2 tsp vanilla extract, 1 pinch salt.

1. Whisk flour, yeast, sugar and salt. Add milk, egg, yolk and vanilla; knead 8 minutes until smooth and elastic.
2. Knead in the butter, 2 minutes more, until absorbed. Cover; rise 60-90 minutes in a warm place until doubled.
3. Roll dough 1.5 cm thick. Cut 12 rings with an 8 cm cutter and a 2.5 cm hole cutter. Rest 30 minutes until puffy.
4. Heat oil to 175 C. Fry 3-4 donuts at a time, 60-90 seconds per side, until deep golden. Drain 2 minutes on paper towels.
5. Whisk glaze until smooth and ribbon-like. Dip the top of each warm donut, set 10 minutes, serve within 4 hours."""

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(RECIPE)
print(f"wrote {len(RECIPE)} chars ({len(RECIPE.encode('utf-8'))} bytes) to {path}")
