"""Write the one-line excuse entry to entry.txt.

Reads nothing and writes one deterministic file: the entry text with no
trailing newline, so repeated runs produce byte-identical output.
"""

import os

ENTRY = "Our 40-page apology for the last delay is still with legal, who are on page one and have now asked us to define 'sorry' in writing."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
