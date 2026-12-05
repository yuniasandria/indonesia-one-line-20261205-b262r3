import os
import sys

LINE = "At 4 a.m. on Bromo, the fog lifts off a sea of sand and a 2,329-metre volcano turns pink — then a farmer hands you hot tea, and suddenly nobody here is in a hurry, including you."

def main():
    candidates = []
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            entry_out = os.path.join(entry_out, "entry.txt")
        candidates.append(entry_out)
    candidates.append("/output/entry.txt")
    makefun_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if makefun_dir:
        candidates.append(os.path.join(makefun_dir, "entry.txt"))
    candidates.append("./entry.txt")
    candidates.append("/tmp/entry.txt")

    ok = False
    for path in candidates:
        try:
            parent = os.path.dirname(os.path.abspath(path))
            os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(LINE + "\n")
            ok = True
        except OSError:
            continue
    if not ok:
        sys.exit(1)
    sys.exit(0)

if __name__ == "__main__":
    main()
