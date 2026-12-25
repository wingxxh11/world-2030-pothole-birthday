import os

LINE = 'By 2030, the city will text, "Your Maple Street pothole turns 4 today," then mark the ticket "celebrated" instead of sending a crew.'


def validate(line):
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if len(line) < 1 or len(line) > 180:
        raise ValueError("line must be between 1 and 180 characters")


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
