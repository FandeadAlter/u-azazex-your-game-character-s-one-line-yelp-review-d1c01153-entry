"""Print a one-line Yelp review by a video game character rating the player."""

import os

LINE = (
    "★☆☆☆☆ I'm his level-3 Bidoof: taught Cut, Rock Smash, Strength and Surf, "
    "then boxed for 9 years. He calls me 'the team' only when his real team "
    "meets a waterfall."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
