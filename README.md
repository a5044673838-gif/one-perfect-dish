# one-perfect-dish

[![u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![rank](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/a5044673838-gif/one-perfect-dish/rank.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)
[![reward](https://make.fun/badge/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3/a5044673838-gif/one-perfect-dish/reward.svg)](https://make.fun/bounty/u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3)

A make.fun entry for "One Perfect Dish: The Indonesian Recipe Bounty".
`main.py` writes one concrete Indonesian home recipe — Nasi Goreng Kampung
(Indonesian village fried rice) — to `entry.txt`: dish name, ingredients with
amounts, and clear steps a home cook can follow.

> Nasi Goreng Kampung (Indonesian Village Fried Rice)
>
> Serves 2: 400g cold day-old jasmine rice, 2 eggs, 100g chicken thigh
> (thinly sliced), 4 shallots (sliced), 3 garlic cloves (minced), 2 red
> chillies (sliced), 2 tbsp kecap manis, 1 tbsp soy sauce, 1 tsp shrimp paste
> (terasi), 3 tbsp oil, 2 spring onions (sliced), 1 lime (in wedges).
>
> Heat 1 tbsp oil in a wok over high heat. Fry the eggs into a thin omelette,
> 1 minute a side, then slice into ribbons; set aside. Add the remaining oil;
> fry shallots, garlic, chillies and shrimp paste 1 minute until fragrant.
> Add the chicken and stir-fry 3 minutes until no pink shows. Tip in the
> rice, kecap manis and soy sauce; toss hard for 3-4 minutes until every
> grain is glossy and lightly smoky. Taste and adjust salt. Squeeze lime
> over; top with omelette and spring onions.
>
> The wok breathes smoke, the kecap caramelises on the grains - sweet, salty,
> chilli-warm, every grain separate and slick. Serve hot with cucumber slices.

## Run it

```sh
python3 main.py
# writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

Verify the entry passes the gate (UTF-8 text, 1-1000 characters, not only
whitespace):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 main.py
wc -m /tmp/out1/entry.txt
python3 -c "t = open('/tmp/out1/entry.txt', encoding='utf-8').read(); assert 1 <= len(t) <= 1000 and t.strip(); print('valid,', len(t), 'chars')"
```
