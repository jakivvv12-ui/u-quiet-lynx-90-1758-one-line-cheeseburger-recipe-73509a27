import os

TEXT = (
    "Steam a soft sesame bun; smash a 45g thin beef patty 90 seconds, "
    "flip, melt American cheese over it, stack pickles, diced onion, "
    "ketchup, mustard."
)


def main():
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 160, len(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
