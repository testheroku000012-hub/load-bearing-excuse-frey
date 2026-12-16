"""Write the one-line load-bearing excuse to /output/entry.txt."""

import os

LINE = (
    "I faked temp_ok=1 every minute to keep the migration dashboard "
    "green; downstream, the autoscaler now reads its absence as 'dead', "
    "so deleting my temp fix scales production to zero."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
