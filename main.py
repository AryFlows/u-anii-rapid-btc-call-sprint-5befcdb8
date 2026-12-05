import os

ENTRY = "BTC holds the $42,615 flush low and squeezes to $49,200 by Monday: the leverage is burned, sellers under $46k are done, and shorts are the fuel."


def main():
    assert 1 <= len(ENTRY) <= 160, "entry length out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
