import os

ENTRY = "BTC flushed to $42,000, held, and squeezes to $49,200 by Monday: leverage is burned, sellers under $46k are done, shorts are the fuel."


def main():
    assert 1 <= len(ENTRY) <= 160, "entry length out of range"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "entry must not have padding"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    payload = ENTRY + "\n"
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)


if __name__ == "__main__":
    main()
