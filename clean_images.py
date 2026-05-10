#!/usr/bin/env python3
"""
clean_images.py

Command-line utility to remove metadata and visible AI watermarks from images.

This script is intended to support the `image-sanitize` skill.  It processes
one or more image files, strips all metadata (EXIF, IPTC, XMP, C2PA) and
optionally attempts to remove visible AI watermarks such as the Gemini sparkle.

Example usage:

    python clean_images.py --input photo.jpg avatar.png --output-dir ./out --remove-watermark

Dependencies: Pillow (for image manipulation).  Install via `pip install pillow`.
"""

import argparse
import os
from typing import Iterable

try:
    from PIL import Image
except ImportError as exc:
    raise SystemExit("Pillow is required. Install it with `pip install pillow`." ) from exc


def remove_metadata(img: Image.Image) -> Image.Image:
    """Return a copy of the image without metadata by re-encoding pixel data."""
    data = list(img.getdata())
    cleaned = Image.new(img.mode, img.size)
    cleaned.putdata(data)
    return cleaned


def remove_visible_watermark(img: Image.Image) -> Image.Image:
    """
    Placeholder for visible watermark removal.

    Currently, this function returns the input image unchanged.  To remove
    watermarks such as the Gemini sparkle, implement reverse-alpha blending
    here or integrate an existing library (e.g. @pilio/gemini-watermark-remover
    via a Python/JS bridge).
    """
    return img


def process_file(path: str, output_dir: str, remove_watermark: bool) -> None:
    """Open an image, clean it and write it into the output directory."""
    with Image.open(path) as im:
        cleaned = remove_metadata(im)
        if remove_watermark:
            cleaned = remove_visible_watermark(cleaned)
        # Ensure output directory exists
        os.makedirs(output_dir, exist_ok=True)
        base = os.path.basename(path)
        cleaned_path = os.path.join(output_dir, f"cleaned-{base}")
        # Determine format from original suffix
        ext = os.path.splitext(cleaned_path)[1].lower().lstrip('.')
        format = None if ext == '' else ext.upper()
        cleaned.save(cleaned_path, format=format)


def main() -> None:
    parser = argparse.ArgumentParser(description="Remove metadata and AI watermarks from images.")
    parser.add_argument('--input', nargs='+', required=True, help='Input image file paths')
    parser.add_argument('--output-dir', default='.', help='Directory for cleaned images')
    parser.add_argument('--remove-watermark', action='store_true', help='Attempt to remove visible AI watermarks')
    args = parser.parse_args()

    for inp in args.input:
        print(f"Cleaning {inp}...")
        process_file(inp, args.output_dir, args.remove_watermark)
    print("All files processed.")


if __name__ == '__main__':
    main()