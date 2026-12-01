"""The Dinner Table Argument Line.

Writes one sharp, funny sentence arguing an unpopular food opinion
to /output/entry.txt (or ./output/entry.txt when run locally).
"""
import os

LINE = "Putting ranch on everything is the culinary equivalent of shouting I have no opinion at a debate."
# 97 characters, 17 words, one sentence, one line: the opinion is that
# drowning every dish in ranch means bringing no taste of your own.

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = os.path.join("output", "entry.txt")
        os.makedirs("output", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to {path}")

if __name__ == "__main__":
    main()
