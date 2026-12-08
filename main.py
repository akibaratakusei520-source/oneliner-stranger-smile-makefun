"""Entry for make.fun's "One sentence that makes a stranger smile".

The program writes ONE sentence (at most 280 characters) to
/output/entry.txt: a warm, slightly cheeky word to a complete
stranger, telling them their day is secretly about to get better.
"""
import os

SENTENCE = "Excuse me \u2014 you have the smile of someone whose day is secretly about to get a lot better, and I just wanted you to hear it before it happens."


def main():
    assert 1 <= len(SENTENCE) <= 280, "sentence must be 1-280 characters"
    assert SENTENCE.count(".") == 1 and "http" not in SENTENCE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
