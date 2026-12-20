#!/usr/bin/env python3
"""Entry program for the make.fun bounty 'Caught Red-Handed: The Guilty Cat'.

It takes the funny photo-style image shipped in this repository
(media-generation-a-funny-photo-style-image-of-a-0-00869dde-f8bd-4937-9d92-0cb486fe790c.webp,
1408x1760) and writes it out as one image to /output/entry.png,
making sure the output is at least 1024x1024 pixels and no larger than 1 MiB.

The picture itself was generated beforehand and reviewed by the entrant:
a dramatically guilty cat sitting next to a freshly knocked-over coffee
mug, pretending it had nothing to do with it.
"""

import os
import shutil
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(
    HERE,
    "media-generation-a-funny-photo-style-image-of-a-0-00869dde-f8bd-4937-9d92-0cb486fe790c.webp",
)
OUTPUT = "/output/entry.png"
MAX_BYTES = 1024 * 1024  # 1 MiB
MIN_SIDE = 1024


def write_with_pillow():
    from PIL import Image

    with Image.open(SOURCE) as img:
        img = img.convert("RGB")
        if img.width < MIN_SIDE or img.height < MIN_SIDE:
            raise SystemExit("source image is smaller than 1024x1024")
        img.save(OUTPUT, "PNG", optimize=True)
        if os.path.getsize(OUTPUT) <= MAX_BYTES:
            print("wrote %s (%dx%d, %d bytes, PNG)"
                  % (OUTPUT, img.width, img.height, os.path.getsize(OUTPUT)))
            return
        for quality in (92, 88, 84, 80, 75, 70, 65):
            img.save(OUTPUT, "JPEG", quality=quality, optimize=True)
            if os.path.getsize(OUTPUT) <= MAX_BYTES:
                print("wrote %s (%dx%d, %d bytes, JPEG quality=%d)"
                      % (OUTPUT, img.width, img.height,
                         os.path.getsize(OUTPUT), quality))
                return
        raise SystemExit("could not fit output under 1 MiB")


def write_with_imagemagick():
    for tool in ("magick", "convert"):
        exe = shutil.which(tool)
        if not exe:
            continue
        cmd = [exe, SOURCE, "-quality", "88", "JPEG:" + OUTPUT]
        if subprocess.run(cmd).returncode == 0 and os.path.exists(OUTPUT):
            if os.path.getsize(OUTPUT) <= MAX_BYTES:
                print("wrote %s with %s" % (OUTPUT, tool))
                return
    raise SystemExit("no image tool available (need Pillow or ImageMagick)")


def main():
    os.makedirs("/output", exist_ok=True)
    if not os.path.exists(SOURCE):
        raise SystemExit("missing source image: %s" % SOURCE)
    try:
        import PIL  # noqa: F401
    except ImportError:
        write_with_imagemagick()
    else:
        write_with_pillow()


if __name__ == "__main__":
    main()
