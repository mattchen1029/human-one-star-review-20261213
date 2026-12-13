"""Write a one-line product review of being human."""

import os

REVIEW = (
    "Would not repurchase: the brain replays embarrassing moments at 3am, "
    "the knees comment on stairs, and sleep is sold separately: "
    "\u2605\u2605\u2606\u2606\u2606"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    main()
