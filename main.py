import os

LINE = (
    '"Vienna" by Billy Joel: I replay '
    "'slow down, you crazy child' at 1.25x speed "
    "every deadline night, which is exactly why "
    "Billy sounds so worried about me."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(len(LINE))


if __name__ == "__main__":
    main()
