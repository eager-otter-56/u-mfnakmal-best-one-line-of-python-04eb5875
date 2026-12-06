import os

ENTRY = "print('\\n'.join(f'{w}: {\"#\"*c}' for w,c in __import__('collections').Counter(map(len,open(0).read().split())).most_common()))"
# Word-length histogram: reads words from stdin, prints one "length: ###" bar per
# word length, most common first. Runs as written; empty stdin prints one blank line.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 500, "entry must be 1-500 chars"
    assert ENTRY.count("\n") == 0, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
