import os

ENTRY = (
    "Mix 210g flour+40g cornmeal, 2tsp baking powder+½tsp soda, ½tsp salt "
    "in 300ml buttermilk, egg, 30g butter; rest lumpy 10min, fry 60ml at "
    "180°C, flip on popped bubbles/set edges, 45s: lacy-crisp rims."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
