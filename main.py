# One image prompt that always works: swap in any subject and the
# forced details (warm side light, one red accent, film grain) carry it.
import os

LINE = (
    "[subject], golden-hour side light, shallow depth of field, "
    "one red object in frame, shot on 35mm film, no text"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
