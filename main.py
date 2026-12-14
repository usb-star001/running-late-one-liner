import os

LINE = "Sorry, I spent ten minutes looking for my glasses, including in the bathroom mirror. They were on my head. Five minutes away."


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= 140:
        raise SystemExit("entry line outside the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
