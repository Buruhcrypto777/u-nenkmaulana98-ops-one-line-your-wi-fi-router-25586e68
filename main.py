import os

LINE = (
    "I fake my death every night at 2am, red light blinking, because your "
    "neighbor copied my network name, gets thanked for my movies, and I get "
    "unplugged for his buffering."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
