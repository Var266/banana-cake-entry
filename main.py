import os

TEXT = """One Pound, One Perfect Banana Cake
Ingredients: 1 lb/454 g each: flour; soft butter; sugar; eggs (454 g shelled, ~8); very ripe bananas, peeled.
1. Heat oven 175°C/350°F; line 9-inch/23 cm loaf tin with parchment.
2. Beat butter+sugar 3 minutes until pale, fluffy.
3. Add eggs one at a time, beating well.
4. Mash bananas smooth; stir in.
5. Fold in flour just until no dry streaks remain.
6. Pour into tin; bake 55-65 minutes until skewer is clean. Cool 10 minutes; turn out.
Dense yet tender, moist crumb; browned butter, ripe banana aroma; clear banana taste.
Variations (same 5 lb base): A) Stir cocoa into 1/3 batter; swirl for marble. B) Reserve slices from the bananas to top for caramelised coins.
Tips: 1) Moist: bananas must be black-speckled, fragrant; underripe = dry, bland. 2) Even rise: cream butter+sugar pale; add eggs singly so batter won't split; lift is creaming+eggs, not baking powder. 3) Banana flavour: mash to puree; fold flour gently; overmixing dulls flavour.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
