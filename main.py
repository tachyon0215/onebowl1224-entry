import os

LINE = (
    "Fold a drained tuna pouch into 150g cottage cheese with chili crisp, "
    "lemon zest and diced cucumber: it eats like tuna salad, but the mayo "
    "is secretly ~35g of protein."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
