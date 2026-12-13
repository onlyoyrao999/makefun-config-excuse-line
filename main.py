import os

LINE = "In my defense, the 400-line config lets Hello World fail in staging, production, and three regions — exactly like a real service."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
