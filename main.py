"""Config excuse one-liner entry.

Writes a single joke line to /output/entry.txt.
"""
import os

LINE = (
    "Sure, one print() works — the other 399 lines are load-bearing YAML so "
    "Hello World knows which region to be down in."
)


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
