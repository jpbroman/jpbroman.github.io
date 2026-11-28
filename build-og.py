#!/usr/bin/env python3
"""Build the 1200x630 social-preview image from assets/profile.jpg."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "assets" / "profile.jpg"
OUTPUT = ROOT / "assets" / "profile-og.jpg"

WIDTH, HEIGHT = 1200, 630
NAVY = (13, 32, 53)
NAVY_2 = (20, 49, 78)
TEAL = (14, 165, 164)
TEXT = (232, 240, 247)
MUTED = (154, 177, 196)


def load_font(size: int, *, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    names = (
        "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
        "LiberationSans-Bold.ttf" if bold else "LiberationSans-Regular.ttf",
    )
    directories = (
        Path("/usr/share/fonts/truetype/dejavu"),
        Path("/usr/share/fonts/truetype/liberation2"),
        Path("/usr/share/fonts/truetype/liberation"),
    )
    for directory in directories:
        for name in names:
            candidate = directory / name
            if candidate.exists():
                return ImageFont.truetype(str(candidate), size)
    return ImageFont.load_default()


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"Missing profile photo: {SOURCE}")

    image = Image.new("RGB", (WIDTH, HEIGHT), NAVY)
    draw = ImageDraw.Draw(image)

    draw.rectangle((790, 0, WIDTH, HEIGHT), fill=NAVY_2)
    draw.rectangle((0, 0, 14, HEIGHT), fill=TEAL)
    draw.rounded_rectangle((56, 54, 724, 576), radius=28, outline=(37, 69, 99), width=2)

    photo = Image.open(SOURCE).convert("RGB")
    crop_size = (382, 520)
    resample = getattr(Image, "Resampling", Image).LANCZOS
    photo = ImageOps.fit(photo, crop_size, method=resample, centering=(0.5, 0.25))

    mask = Image.new("L", crop_size, 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, crop_size[0] - 1, crop_size[1] - 1), radius=28, fill=255
    )
    image.paste(photo, (794, 55), mask)

    draw.text((84, 108), "Peter Broman", font=load_font(62, bold=True), fill="white")
    draw.text((86, 190), "Senior Software Engineer", font=load_font(31, bold=True), fill=TEAL)

    body_font = load_font(25)
    for index, line in enumerate(
        (
            "30+ years in backend, distributed systems,",
            "embedded software and telecom.",
            "Immediately available for employment.",
        )
    ):
        draw.text((86, 270 + index * 43), line, font=body_font, fill=TEXT)

    draw.text(
        (86, 508),
        "Umeå, Sweden  ·  C#/.NET  ·  C++  ·  Java  ·  Python  ·  React",
        font=load_font(19),
        fill=MUTED,
    )

    image.save(OUTPUT, quality=92, optimize=True)
    print(f"Wrote {OUTPUT} ({WIDTH}x{HEIGHT})")


if __name__ == "__main__":
    main()
