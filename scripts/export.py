"""Export a square avatar without replacing existing files. Requires Pillow."""
import argparse
from pathlib import Path
from PIL import Image, ImageOps

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--size", type=int, choices=[512, 1024], default=512)
    args = parser.parse_args()
    try:
        with Image.open(args.source) as source:
            if source.width != source.height or source.width < args.size:
                parser.error("Provide a square master at least as wide as the requested size.")
            icon = ImageOps.exif_transpose(source).convert("RGBA")
            icon = icon.resize((args.size, args.size), Image.Resampling.LANCZOS)
            icon.info.clear()
            args.folder.mkdir(parents=True, exist_ok=True)
            path = args.folder / f"{args.source.stem}-{args.size}.png"
            with path.open("xb") as output:
                icon.save(output, format="PNG")
            print(path)
    except OSError as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
