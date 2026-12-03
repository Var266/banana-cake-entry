import os

TEXT = """Perfect Banana Pound Cake
Ingredients: 1 lb (454 g) plain flour, 1 lb (454 g) soft butter, 1 lb (454 g) sugar, 1 lb (454 g) eggs without shells, 1 lb (454 g) very ripe bananas.
1. Oven 175°C/350°F. Line 9-inch (23 cm) loaf tin.
2. Beat butter+sugar 3 min until pale, fluffy.
3. Beat in eggs one by one.
4. Stir in smooth-mashed bananas.
5. Fold in flour until just mixed.
6. Bake 55-65 min; skewer must come out clean. Cool 15 min in tin.
Dense yet tender, moist crumb; browned-butter and ripe-banana aroma; clear banana flavour.
Variations (5x1 lb kept): A Marbled cocoa: swirl cocoa through one-third of batter. B Banana coins: top with slices from the measured bananas; they caramelise.
Tips: 1 Moist: use evenly black, fragrant bananas; pale fruit gives dry, bland crumb. 2 Rise: cream butter-sugar pale and add eggs one by one; trapped air lifts it, splitting sinks it. 3 Flavour: puree bananas smooth and stop mixing when flour vanishes; overmixing dulls banana and toughens crumb."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
