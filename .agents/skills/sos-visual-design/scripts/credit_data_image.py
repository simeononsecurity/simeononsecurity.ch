"""Append a visible copyright footer to a static sRGB data image."""

import argparse
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from PIL import Image, ImageDraw, ImageFont, ImageOps


CREDIT = "© SimeonOnSecurity"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="existing static RGB or grayscale graphic")
    parser.add_argument("output", type=Path, help="new PNG or lossless WebP")
    parser.add_argument("--theme", choices=("light", "dark"), default="light")
    parser.add_argument("--font-size", type=int, help="credit font size in pixels")
    args = parser.parse_args()

    output_format = {".png": "PNG", ".webp": "WEBP"}.get(args.output.suffix.lower())
    if not output_format:
        parser.error("Choose a PNG or WebP output path.")
    if args.font_size is not None and args.font_size < 1:
        parser.error("Font size must be positive.")
    try:
        with Image.open(args.input) as source:
            if getattr(source, "is_animated", False) or source.mode not in {"RGB", "RGBA", "P", "L", "LA", "1"}:
                parser.error("Use a single RGB or grayscale image, or add the credit in its native renderer.")
            image = ImageOps.exif_transpose(source).convert("RGBA")
            profile = source.info.get("icc_profile")

        font_size = args.font_size if args.font_size is not None else max(12, round(image.width * 0.024))
        font = ImageFont.load_default(size=font_size)
        left, top, right, bottom = font.getbbox(CREDIT)
        margin = max(4, font_size // 2)
        if right - left + 2 * margin > image.width:
            parser.error("The credit does not fit. Use a smaller font or a wider original.")
        ink, paper = ("#222222", "#ffffff") if args.theme == "light" else ("#d0d0d3", "#161617")
        result = Image.new("RGBA", (image.width, image.height + bottom - top + 2 * margin), paper)
        result.paste(image, (0, 0))
        ImageDraw.Draw(result).text((image.width - margin - right, image.height + margin - top),
                                    CREDIT, font=font, fill=ink)

        options = {"lossless": True, "exact": True} if output_format == "WEBP" else {}
        if profile:
            options["icc_profile"] = profile
        # Publish only a finished file, and never replace the source or an earlier export.
        with NamedTemporaryFile(dir=args.output.parent) as temp:
            result.save(temp, format=output_format, **options)
            temp.flush()
            os.link(temp.name, args.output)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not create the credited image: {error}\n")


if __name__ == "__main__":
    main()
