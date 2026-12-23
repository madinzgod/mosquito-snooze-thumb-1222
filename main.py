"""Mosquito one-liner entry writer."""

import os

LINE = "3:07 a.m. by your alarm clock, I bit your snooze thumb. See you at 3:16."


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
