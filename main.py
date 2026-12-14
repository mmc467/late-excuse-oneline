#!/usr/bin/env python3
"""Print the one-line excuse entry (revised after a read-through) and write it to /output/entry.txt if possible."""

LINE = "Sorry I'm late — I got ready early, sat on my bed 'for one second,' and woke up fully dressed like a Sims character whose player walked away."


def main() -> None:
    print(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
