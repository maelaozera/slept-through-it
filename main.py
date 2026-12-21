"""Write one half-asleep excuse for sleeping through the alarm."""

import os

LINE = "I heard my alarm in my dream, snoozed it there, showered, got to work early, then woke up in bed still wearing yesterday's socks."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
