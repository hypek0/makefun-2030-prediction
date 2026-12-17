import os

LINE = "In 2030, Dad's self-driving car will take his 7:12 a.m. shortcut, circle the block 3 times, then park and make him walk the last 40 metres 'for his health'."


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
