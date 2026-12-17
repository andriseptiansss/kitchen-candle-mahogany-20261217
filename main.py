import os

TEXT = """my take on mahogany teakwood, one 240ml jam jar. not their formula, just off the listed notes: mahogany, black teakwood, dark oak, frosted lavender.

soy wax flakes 200g
mahogany fragrance oil 7g
teakwood fragrance oil 4g
dark oak fragrance oil 3g
lavender fragrance oil 2g
16g scent in 200g wax is an 8% load, 216g total pour. wick: CD-12 cotton, jar mouth is 75mm across.

1. glue-dot the wick dead centre, hold it upright with two chopsticks laid over the top.
2. melt the wax in a jug in a pan of water, no direct flame, up to 75C.
3. off the heat at 65C, oils in, stir slow 2 full minutes and scrape the jug sides.
4. pour at about 55C in one go. tap the jar on the counter, bubbles rise out.
5. leave overnight, lid on, cure 10 days before first burn or soy smells weak.
trim the wick to 5mm before every burn, max 4 hours a burn, never leave it lit in an empty room.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
