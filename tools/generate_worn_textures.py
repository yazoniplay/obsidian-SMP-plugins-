"""Generates the worn-armor textures (64x32, vanilla humanoid layout) for the Obsidian set.

Run from the repository root:
    python3 tools/generate_worn_textures.py

Layer 1 (humanoid): helmet, chestplate, shoulder tops, boots.
Layer 2 (humanoid_leggings): leggings (waist band + upper legs).

Layout and glow positions were measured from the in-game reference screenshot:
  * helmet: two wide glowing brow blocks with tall ticks, a dark nose guard, and an open face window
  * chestplate: 2px centre glow column, 1px glowing U-frame (bars on columns 1 and 6), dark core
  * leggings: a full-width glowing band across the hip line, spanning the waist row and top thigh row
  * boots: glowing cuff, dark band, glowing sole
"""

import random
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent / "resourcepack/assets/obsidiansmp/textures/entity/equipment"

D0 = (14, 10, 24, 255)
D1 = (24, 16, 40, 255)
D2 = (36, 25, 58, 255)
D3 = (52, 36, 80, 255)
G1 = (170, 100, 235, 255)
G2 = (205, 140, 245, 255)
G3 = (240, 184, 248, 255)
CLEAR = (0, 0, 0, 0)

DARKS = [D0, D1, D1, D2, D2, D3]


class Face:
    """A rectangular UV region. Coordinates passed to px() are local to the face."""

    def __init__(self, img, x, y, w, h):
        self.img, self.x, self.y, self.w, self.h = img, x, y, w, h

    def fill_noise(self, rng, rows=None):
        r0, r1 = rows if rows else (0, self.h - 1)
        for j in range(r0, r1 + 1):
            for i in range(self.w):
                self.img.putpixel((self.x + i, self.y + j), rng.choice(DARKS))

    def px(self, i, j, color):
        if 0 <= i < self.w and 0 <= j < self.h:
            self.img.putpixel((self.x + i, self.y + j), color)

    def rect(self, i0, j0, i1, j1, color):
        for j in range(j0, j1 + 1):
            for i in range(i0, i1 + 1):
                self.px(i, j, color)

    def pts(self, points, color):
        for i, j in points:
            self.px(i, j, color)


def faces(img, ox, oy, w, h, d):
    """Six faces of a box laid out with the vanilla UV unwrap (w x h x d)."""
    return {
        "top": Face(img, ox + d, oy, w, d),
        "right": Face(img, ox, oy + d, d, h),
        "front": Face(img, ox + d, oy + d, w, h),
        "left": Face(img, ox + d + w, oy + d, d, h),
        "back": Face(img, ox + d + w + d, oy + d, w, h),
    }


def head(img):
    return faces(img, 0, 0, 8, 8, 8)


def body(img):
    return faces(img, 16, 16, 8, 12, 4)


def arm(img):
    return faces(img, 40, 16, 4, 12, 4)


def leg(img):
    return faces(img, 0, 16, 4, 12, 4)


def draw_helmet(img, rng):
    f = head(img)
    for face in f.values():
        face.fill_noise(rng)

    front = f["front"]
    # Brow blocks (cols 0-1 / 6-7, rows 1-2), connecting bars, and tall ticks.
    front.rect(0, 1, 1, 2, G2)
    front.rect(6, 1, 7, 2, G2)
    front.rect(0, 2, 1, 2, G3)
    front.rect(6, 2, 7, 2, G3)
    front.rect(2, 2, 3, 2, G1)
    front.rect(4, 2, 5, 2, G1)
    front.rect(2, 0, 2, 1, G3)
    front.rect(5, 0, 5, 1, G3)
    # Dark nose guard down the centre.
    front.rect(3, 0, 4, 7, D1)
    front.rect(3, 3, 4, 7, D0)
    # Open face window so the wearer's face shows through.
    front.rect(1, 4, 2, 6, CLEAR)
    front.rect(5, 4, 6, 6, CLEAR)
    front.rect(2, 7, 2, 7, CLEAR)
    front.rect(5, 7, 5, 7, CLEAR)

    back = f["back"]
    back.rect(0, 1, 1, 2, G2)
    back.rect(6, 1, 7, 2, G2)
    back.rect(2, 2, 3, 2, G1)
    back.rect(4, 2, 5, 2, G1)
    back.rect(2, 0, 2, 1, G3)
    back.rect(5, 0, 5, 1, G3)
    back.rect(3, 4, 4, 5, D0)

    for side in ("left", "right"):
        f[side].rect(1, 1, 5, 2, G1)
        f[side].rect(2, 0, 3, 1, G3)
        f[side].rect(2, 2, 3, 2, G2)
    f["top"].rect(3, 3, 4, 4, D0)


def draw_chestplate(img, rng):
    b = body(img)
    for face in b.values():
        face.fill_noise(rng)

    front = b["front"]
    # Centre glow column (2px wide, rows 0-2).
    front.rect(3, 0, 4, 2, G2)
    front.rect(4, 0, 4, 1, G3)
    front.rect(3, 0, 3, 0, G1)
    # Shoulders of the U-frame.
    front.pts([(2, 3), (5, 3)], G3)
    # Vertical bars, 1px wide, rows 4-7.
    front.rect(1, 4, 1, 7, G2)
    front.rect(6, 4, 6, 7, G2)
    front.rect(1, 4, 1, 4, G3)
    front.rect(6, 4, 6, 4, G3)
    front.pts([(1, 7), (6, 7)], G1)
    # Dark chest core with a faint lighter plate.
    front.rect(2, 4, 5, 7, D2)
    front.rect(3, 5, 4, 6, D0)
    front.pts([(2, 3), (5, 3)], G3)
    front.pts([(3, 3), (4, 3)], D3)

    back = b["back"]
    back.pts([(2, 1), (5, 1)], G2)
    back.pts([(1, 3), (2, 3), (1, 4), (2, 5), (5, 3), (6, 3), (6, 4), (5, 5)], G2)
    back.pts([(1, 4), (6, 4)], G1)
    back.pts([(3, 5), (4, 5)], G1)
    back.pts([(3, 8), (4, 8)], D3)
    back.pts([(2, 9), (5, 9)], G1)

    # Arms: only the shoulder cap is armored; below it the wearer's bare arm shows.
    a = arm(img)
    for face in a.values():
        face.fill_noise(rng, rows=(0, 3))
    for key in ("right", "left", "front", "back"):
        a[key].rect(0, 4, a[key].w - 1, a[key].h - 1, CLEAR)
    a["right"].pts([(3, 1), (2, 2), (1, 3)], G3)
    a["left"].pts([(0, 1), (1, 2), (2, 3)], G3)
    a["front"].pts([(3, 0), (2, 1), (1, 2), (0, 3)], G2)
    a["back"].pts([(0, 0), (1, 1), (2, 2), (3, 3)], G2)


def draw_boots(img, rng):
    l = leg(img)
    for key, face in l.items():
        if key == "top":
            face.fill_noise(rng)
            continue
        # Boots only cover the bottom six rows of the leg box.
        face.fill_noise(rng, rows=(6, 11))
        face.rect(0, 6, face.w - 1, 6, D3)
        face.rect(0, 7, face.w - 1, 7, G3)
        face.rect(0, 8, face.w - 1, 8, G2)
        face.rect(0, 9, face.w - 1, 9, D2)
        face.rect(0, 10, face.w - 1, 10, G1)
        face.rect(0, 11, face.w - 1, 11, G3)
    l["back"].rect(0, 7, 3, 8, D2)
    l["back"].rect(0, 10, 3, 10, D2)


def draw_leggings(img, rng):
    l = leg(img)
    for key, face in l.items():
        if key == "top":
            face.fill_noise(rng)
        else:
            face.fill_noise(rng, rows=(0, 8))
    # Glowing band across the top of the thighs (continues the waist band on the body box).
    for key in ("front", "back", "left", "right"):
        l[key].rect(0, 0, l[key].w - 1, 0, G3)
        l[key].rect(0, 1, l[key].w - 1, 1, G1)
    l["front"].pts([(1, 4), (2, 4)], D3)
    l["back"].pts([(1, 5), (2, 7)], G2)

    b = body(img)
    for key, face in b.items():
        if key == "top":
            continue
        # Waist piece: bottom four rows of the body box, with the full-width glow band last.
        face.fill_noise(rng, rows=(8, 11))
        face.rect(0, 11, face.w - 1, 11, G2)
    b["front"].rect(0, 11, 7, 11, G2)
    b["front"].pts([(0, 11), (3, 11), (7, 11)], G3)
    b["front"].pts([(1, 11), (5, 11)], G1)
    b["back"].rect(0, 11, 7, 11, G1)
    b["back"].pts([(1, 11), (4, 11), (6, 11)], G3)


def main():
    layer1 = Image.new("RGBA", (64, 32), CLEAR)
    draw_helmet(layer1, random.Random(11))
    draw_chestplate(layer1, random.Random(12))
    draw_boots(layer1, random.Random(13))

    layer2 = Image.new("RGBA", (64, 32), CLEAR)
    draw_leggings(layer2, random.Random(22))

    for subdir, img in (("humanoid", layer1), ("humanoid_leggings", layer2)):
        out = BASE / subdir / "obsidian.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out)
        print("wrote", out)


if __name__ == "__main__":
    main()
