#!/usr/bin/env python3
"""Write one concrete Indonesian recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. No network, no files read outside this repository.
"""
import os

ENTRY = """Nasi Goreng Kampung (Indonesian Village Fried Rice)

Serves 2: 400g cold day-old jasmine rice, 2 eggs, 100g chicken thigh (thinly sliced), 4 shallots (sliced), 3 garlic cloves (minced), 2 red chillies (sliced), 2 tbsp kecap manis, 1 tbsp soy sauce, 1 tsp shrimp paste (terasi), 3 tbsp oil, 2 spring onions (sliced), 1 lime (in wedges).

Heat 1 tbsp oil in a wok over high heat. Fry the eggs into a thin omelette, 1 minute a side, then slice into ribbons; set aside. Add the remaining oil; fry shallots, garlic, chillies and shrimp paste 1 minute until fragrant. Add the chicken and stir-fry 3 minutes until no pink shows. Tip in the rice, kecap manis and soy sauce; toss hard for 3-4 minutes until every grain is glossy and lightly smoky. Taste and adjust salt. Squeeze lime over; top with omelette and spring onions.

The wok breathes smoke, the kecap caramelises on the grains - sweet, salty, chilli-warm, every grain separate and slick. Serve hot with cucumber slices."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
