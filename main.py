import os

RECIPE = """Homemade Coco Mademoiselle-inspired perfume (about 30 ml)

You need: small dark spray bottle, measuring cup, spoon, coffee filter.
Base: 25 ml perfumer's alcohol or 100-proof vodka.

Add in this order, swirling after each:
Base: 8 drops patchouli, 5 vetiver, 6 vanilla, 4 white musk oil.
Heart: 8 drops May rose (or rose), 6 jasmine, 4 lychee fragrance oil.
Top: 10 drops Sicilian orange (or sweet orange), 8 bergamot.

My twist: a little extra lychee makes it brighter and more playful for daytime wear.
Cap and shake 30 seconds. Rest in a dark cupboard 3 days, shaking once daily. If cloudy, pour through a coffee filter into the spray bottle.
Patch test on inner wrist, wait 24 hours before wearing. Use within 3 months.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE.rstrip("\n") + "\n")
