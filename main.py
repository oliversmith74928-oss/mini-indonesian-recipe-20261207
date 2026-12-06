#!/usr/bin/env python3
"""One Perfect Dish: Rendang Sapi Padang (West Sumatran beef rendang).

Writes one concrete Indonesian recipe to /output/entry.txt.
Only the Python standard library is used.
"""
import os

RECIPE = """Rendang Sapi Padang — slow-braised beef in spiced coconut milk (serves 4)

Lemongrass, galangal and toasted coconut scent the kitchen as the beef turns spoon-tender in a dark, oily sauce.

Ingredients: 800 g beef chuck in 4 cm cubes; 400 ml coconut milk; 2 lemongrass stalks, bruised; 3 kaffir lime leaves; 2 bay leaves; 1 cinnamon stick; 3 tbsp toasted grated coconut (kerisik); 1 tbsp palm sugar; 1 tsp salt.
Spice paste, blended smooth: 8 soaked dried red chillies; 6 shallots; 4 garlic cloves; 3 cm each ginger, galangal, turmeric; 1 tsp coriander seeds.

1. Fry the paste over medium heat, 5 minutes, until the oil separates.
2. Add the beef, leaves and cinnamon; stir to coat, 2 minutes.
3. Add coconut milk; simmer covered on low for 2 hours, stirring every 20 minutes.
4. Stir in kerisik, palm sugar and salt; cook uncovered 30 minutes more, until the sauce is dark and oily and the beef yields to a spoon.
5. Rest 10 minutes. Serve with steamed rice.
"""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
