#!/usr/bin/env python3
"""Ingredient Substitution Finder - find swaps for missing ingredients."""
import argparse

SUBSTITUTES = {
    "butter": [("Ghee", "1:1, richer flavour"), ("Olive oil", "3/4 cup per 1 cup butter"),
               ("Coconut oil", "1:1, adds coconut flavour")],
    "egg": [("Flaxseed + water", "1 tbsp flaxseed + 3 tbsp water per egg, rest 5 min"),
            ("Mashed banana", "1/4 cup per egg, best for baking"),
            ("Yogurt", "1/4 cup per egg, keeps bakes moist")],
    "milk": [("Soy milk", "1:1"), ("Almond milk", "1:1, slightly nutty"),
             ("Water + butter", "1 cup water + 1 tbsp butter per cup of milk")],
    "sugar": [("Honey", "3/4 cup per 1 cup sugar, reduce liquid slightly"),
              ("Jaggery", "1:1, adds caramel notes"),
              ("Maple syrup", "3/4 cup per 1 cup sugar")],
    "all-purpose flour": [("Whole wheat flour", "1:1, denser result"),
                          ("Oat flour", "1:1, blend rolled oats finely"),
                          ("Rice flour", "Use 7/8 cup per 1 cup, best for crisp bakes")],
    "baking powder": [("Baking soda + lemon juice", "1/4 tsp soda + 1/2 tsp lemon juice per 1 tsp powder"),
                      ("Baking soda + yogurt", "1/4 tsp soda + 1/2 cup yogurt per 1 tsp powder")],
    "soy sauce": [("Tamari", "1:1, gluten-free"), ("Worcestershire sauce", "1:1, sweeter and tangier"),
                  ("Salt + water", "Pinch of salt dissolved in water, in a pinch")],
    "heavy cream": [("Milk + butter", "3/4 cup milk + 1/4 cup melted butter per cup"),
                    ("Coconut cream", "1:1, great for curries and desserts")],
    "lemon juice": [("Vinegar", "1/2 tsp vinegar per 1 tsp lemon juice"),
                    ("Orange juice", "1:1, sweeter and less tart")],
    "garlic": [("Garlic powder", "1/8 tsp per clove"), ("Asafoetida (hing)", "Tiny pinch per clove"),
               ("Ginger", "Similar warmth, different flavour")],
}


def find(ingredient):
    key = ingredient.strip().lower()
    if key in SUBSTITUTES:
        print(f"\nSubstitutes for {ingredient.title()}:")
        for sub, note in SUBSTITUTES[key]:
            print(f"  - {sub}: {note}")
        return True
    close = [k for k in SUBSTITUTES if key in k or k in key]
    if close:
        print(f"No exact match for '{ingredient}'. Did you mean: {', '.join(close)}?")
        return False
    print(f"No substitute known for '{ingredient}'. Try one of: {', '.join(sorted(SUBSTITUTES))}.")
    return False


def demo():
    for item in ["butter", "egg", "soy sauce", "saffron"]:
        find(item)


def main():
    ap = argparse.ArgumentParser(description="Find substitutes for missing ingredients.")
    ap.add_argument("ingredient", nargs="?", help="Ingredient to replace")
    ap.add_argument("--demo", action="store_true", help="Show demo lookups")
    ap.add_argument("--list", action="store_true", help="List all known ingredients")
    args = ap.parse_args()
    if args.demo:
        demo()
        return
    if args.list:
        print("Known ingredients: " + ", ".join(sorted(SUBSTITUTES)))
        return
    if args.ingredient:
        find(args.ingredient)
        return
    print("Known ingredients: " + ", ".join(sorted(SUBSTITUTES)))
    while True:
        name = input("\nIngredient to replace (or 'exit'): ").strip()
        if name.lower() in ("exit", "quit", ""):
            break
        find(name)


if __name__ == "__main__":
    main()
