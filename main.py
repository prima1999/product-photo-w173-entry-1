import os

# One locked studio setup; a seller swaps only the product and its finish.
LINES = [
    "FORMULA (swap only [PRODUCT] + [FINISH]):",
    "'Studio e-commerce photo of [PRODUCT], [FINISH], centred",
    "three-quarter view, 45 degrees at product height, on a",
    "seamless warm-white sweep; softbox upper-left, fill card",
    "right, faint rim light, soft shadow below; 85mm lens,",
    "f/8, label tack-sharp;",
    "catalogue style, true colour, square crop, fills 75%",
    "of frame; no hands, props, text or watermark.'",
    "EXAMPLE: 'Studio e-commerce photo of an amber glass",
    "candle jar, brushed-brass lid, centred three-quarter",
    "view, 45 degrees at jar height, on a seamless warm-white",
    "sweep; softbox upper-left, fill card right, faint rim",
    "light, soft shadow below; 85mm lens, f/8, label",
    "tack-sharp;",
    "catalogue style, true colour, square crop, fills 75%",
    "of frame; no hands, props, text or watermark.'",
]


def render():
    return " ".join(LINES) + "\n"


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear stale files inside the output folder, never the folder itself.
    for name in sorted(os.listdir(out_dir)):
        stale = os.path.join(out_dir, name)
        if os.path.isfile(stale):
            os.remove(stale)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(render())
    os.chmod(out_dir, 0o755)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
