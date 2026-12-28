import os

LINE = (
    "You never dust me, you still call me NETGEAR-5G, "
    "and at 99% you whispered 'please' to the laptop, "
    "so I kept the last 1% as severance."
)


def main():
    assert 1 <= len(LINE) <= 180 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
