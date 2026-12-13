import os

TEXT = (
    "Cuff Bloom, 10ml spray. "
    "1 Jam jar: 8ml vodka + half teaspoon glycerine, stir. "
    "2 Top: bergamot 4 drops, Sicilian orange 3. "
    "3 Heart: lychee 3, May rose 2, jasmine 2. "
    "4 Base: patchouli 1 drop, vetiver 1, vanilla pod tip, white musk pinch. "
    "5 Cover, lid on, rest 2 hours untouched, then strain into a dark spray bottle. "
    "Spray inside shirt cuff; warmth lifts a soft rose trail all afternoon."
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
