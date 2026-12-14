import os

TEXT = (
    "Warm-Palm Coco (10 ml). "
    "Add 4 drops patchouli, 2 vetiver, 1 vanilla, 4 white musk, 3 May rose, 2 jasmine, 2 lychee, 4 Sicilian orange, 3 bergamot to 10 ml vodka in a roller bottle. "
    "Roll between warm palms 2 minutes, rest 12 hours, roll again before first use. "
    "Warming blends the vanilla into patchouli so the drydown turns sweet, not smoky."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 800
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    assert os.path.getsize(path) > 0


if __name__ == "__main__":
    main()
