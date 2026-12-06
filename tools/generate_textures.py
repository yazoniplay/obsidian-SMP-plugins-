"""Generates the 16x16 inventory textures for the Obsidian armor set.

Run from the repository root:
    python3 tools/generate_textures.py

Writes resourcepack/assets/obsidiansmp/textures/item/<piece>.png.
Each piece is drawn as a list of filled rectangles (x0, y0, x1, y1 inclusive, pixel coordinates)
using the palette below: dark obsidian body, mid/high obsidian edges, and purple glowing trim.
"""

from pathlib import Path

from PIL import Image

SIZE = 16

DARK = (20, 14, 31, 255)
MID = (42, 29, 61, 255)
HIGH = (64, 46, 92, 255)
GLOW = (182, 107, 255, 255)
GLOW_BRIGHT = (224, 179, 255, 255)

# Each entry: (color, x0, y0, x1, y1). Drawn in order, later entries paint over earlier ones.
PIECES = {
    "obsidian_helmet": [
        (MID, 4, 2, 11, 2),        # crown ridge
        (DARK, 3, 3, 12, 11),      # head shell
        (MID, 2, 1, 3, 4),         # left horn
        (MID, 12, 1, 13, 4),       # right horn
        (HIGH, 3, 3, 3, 10),       # left edge highlight
        (GLOW, 5, 6, 6, 7),        # left eye
        (GLOW, 9, 6, 10, 7),       # right eye
        (GLOW_BRIGHT, 5, 6, 5, 6),
        (GLOW_BRIGHT, 9, 6, 9, 6),
        (HIGH, 6, 10, 9, 10),      # mouth slot
        (GLOW, 4, 12, 11, 12),     # lower trim
    ],
    "obsidian_chestplate": [
        (MID, 0, 2, 3, 6),         # left pauldron
        (MID, 12, 2, 15, 6),       # right pauldron
        (GLOW, 1, 4, 2, 4),        # left pauldron glow
        (GLOW, 13, 4, 14, 4),      # right pauldron glow
        (DARK, 3, 3, 12, 14),      # torso
        (HIGH, 4, 3, 11, 3),       # collar
        (GLOW, 5, 6, 5, 11),       # left trim
        (GLOW, 10, 6, 10, 11),     # right trim
        (GLOW, 5, 11, 10, 11),     # chest base trim
        (MID, 7, 7, 8, 9),         # core
        (GLOW_BRIGHT, 7, 8, 8, 8), # core glow
        (GLOW, 3, 14, 12, 14),     # belt
    ],
    "obsidian_leggings": [
        (DARK, 3, 2, 12, 3),       # waistband
        (GLOW, 3, 4, 12, 4),       # glowing belt
        (DARK, 3, 5, 7, 14),       # left leg
        (DARK, 8, 5, 12, 14),      # right leg
        (HIGH, 5, 6, 5, 13),       # left seam
        (HIGH, 10, 6, 10, 13),     # right seam
        (GLOW, 3, 10, 7, 10),      # left knee band
        (GLOW, 8, 10, 12, 10),     # right knee band
    ],
    "obsidian_boots": [
        (DARK, 3, 3, 7, 10),       # left shaft
        (DARK, 8, 3, 12, 10),      # right shaft
        (DARK, 2, 10, 7, 14),      # left foot
        (DARK, 8, 10, 13, 14),     # right foot
        (GLOW, 3, 8, 7, 8),        # left shaft trim
        (GLOW, 8, 8, 12, 8),       # right shaft trim
        (GLOW_BRIGHT, 2, 14, 7, 14),  # left toe glow
        (GLOW_BRIGHT, 8, 14, 13, 14), # right toe glow
    ],
}


def draw(rects):
    image = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    pixels = image.load()
    for color, x0, y0, x1, y1 in rects:
        assert 0 <= x0 <= x1 < SIZE and 0 <= y0 <= y1 < SIZE, (color, x0, y0, x1, y1)
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                pixels[x, y] = color
    return image


def main():
    out_dir = Path(__file__).resolve().parent.parent / "resourcepack" / "assets" / "obsidiansmp" / "textures" / "item"
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, rects in PIECES.items():
        path = out_dir / f"{name}.png"
        draw(rects).save(path)
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
