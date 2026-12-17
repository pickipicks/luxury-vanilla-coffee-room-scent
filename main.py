"""Velvet Cafe Simmer Pot - a luxury vanilla-coffee room scent recipe.

Entry for make.fun bounty "Luxury Vanilla Coffee Room Scent Recipe".
Writes the recipe as UTF-8 text to /output/entry.txt (1-800 chars).
Runs offline; no network, no secrets, no dependencies.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

RECIPE = """Velvet Café Simmer Pot

Ingredients: 500 ml water; 2 tbsp finely ground dark-roast coffee; 1 vanilla bean, split; 1 cinnamon stick; 1 green cardamom pod, crushed; 2 strips orange peel; 2 whole cloves; 1 tsp brown sugar.

Method: 1. Pour the water into a small saucepan. 2. Stir in the coffee, sugar, cinnamon, cardamom, orange peel and cloves; lay the vanilla bean on top. 3. Warm on low heat until just simmering — never boil. 4. Simmer gently for 20 minutes, topping up with hot water. 5. Rest on a heatproof mat to perfume the room up to 2 hours; reheat to refresh.

Scent: warm espresso softened by creamy vanilla, lifted by cinnamon and cardamom spice and a bright whisper of orange — a quiet café at dusk, in your own kitchen. Room scent only; never apply to skin, never leave unattended."""


def main() -> None:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 800, f"recipe is {len(text)} chars, must be 1-800"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
