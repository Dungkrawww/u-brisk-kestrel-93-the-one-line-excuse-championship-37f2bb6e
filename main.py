import os

LINE = "I moved your file to a folder called 'definitely_not_deleted', then deleted the folder for consistency."

def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only white space, single line.
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 characters, got {len(LINE)}"
    LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
