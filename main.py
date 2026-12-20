import os

LINE = "Don't worry about Sundays anymore. I stopped expecting water, and the light stopped expecting me."


def main() -> None:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be one line of 1-160 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
