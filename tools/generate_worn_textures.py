"""Generates the worn-armor textures (64x32, vanilla humanoid layout) for the Obsidian set.

Run from the repository root:
    python3 tools/generate_worn_textures.py

Layer 1 (humanoid): helmet, chestplate, arms, boots.
Layer 2 (humanoid_leggings): leggings.
Face origins follow the vanilla armor UV layout (head 0,0; legs 0,16; body 16,16; arms 40,16).
"""

import random
from pathlib import Path

from PIL import Image

BASE = Path(__file__).resolve().parent.parent / "resourcepack/assets/obsidiansmp/textures/entity/equipment"

# Palette sampled from the reference screenshot.
D0 = (14, 10, 24, 255)
D1 = (24, 16, 40, 255)
D2 = (36, 25, 58, 255)
D3 = (52, 36, 80, 255)
G1 = (170, 100, 235, 255)
G2 = (205, 140, 245, 255)
G3 = (240, 184, 248, 255)
STRAP = (122, 86, 62, 255)

DARKS = [D0, D1, D1, D2, D2, D3]


class Face:
    """A rectangular UV region. Coordinates passed to px() are local to the face."""

    def __init__(self, img, x, y, w, h):
        self.img, self.x, self.y, self.w, self.h = img, x, y, w, h

    def fill_noise(self, rng):
        for j in range(self.h):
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


def new_layer(seed):
    img = Image.new("RGBA", (64, 32), (0, 0, 0, 0))
    rng = random.Random(seed)
    return img, rng


def head_faces(img):
    return {
        "top": Face(img, 8, 0, 8, 8), "right": Face(img, 0, 8, 8, 8), "front": Face(img, 8, 8, 8, 8),
        "left": Face(img, 16, 8, 8, 8), "back": Face(img, 24, 8, 8, 8),
    }


def body_faces(img):
    return {
        "top": Face(img, 20, 16, 8, 4), "right": Face(img, 16, 20, 4, 12), "front": Face(img, 20, 20, 8, 12),
        "left": Face(img, 28, 20, 4, 12), "back": Face(img, 32, 20, 8, 12),
    }


def arm_faces(img):
    return {
        "top": Face(img, 44, 16, 4, 4), "right": Face(img, 40, 20, 4, 12), "front": Face(img, 44, 20, 4, 12),
        "left": Face(img, 48, 20, 4, 12), "back": Face(img, 52, 20, 4, 12),
    }


def leg_faces(img):
    return {
        "top": Face(img, 4, 16, 4, 4), "right": Face(img, 0, 20, 4, 12), "front": Face(img, 4, 20, 4, 12),
        "left": Face(img, 8, 20, 4, 12), "back": Face(img, 12, 20, 4, 12),
    }


def draw_helmet(img, rng):
    faces = head_faces(img)
    for f in faces.values():
        f.fill_noise(rng)

    front = faces["front"]
    # Glowing eye brows: horizontal bar with an upward tick, mirrored.
    front.rect(1, 1, 3, 1, G2)
    front.rect(4, 1, 6, 1, G2)
    front.pts([(2, 0), (5, 0)], G3)
    front.pts([(1, 1), (6, 1)], G3)
    # Heart-shaped outline under the brows.
    front.pts([(1, 2), (2, 2), (1, 3), (2, 4), (3, 5)], G1)
    front.pts([(6, 2), (5, 2), (6, 3), (5, 4), (4, 5)], G1)
    front.pts([(1, 2), (6, 2)], G2)
    # Dark visor spine and leather strap.
    front.rect(3, 0, 4, 3, D1)
    front.rect(3, 4, 4, 4, STRAP)

    back = faces["back"]
    back.rect(1, 1, 3, 1, G2)
    back.rect(4, 1, 6, 1, G2)
    back.pts([(2, 0), (5, 0), (2, 2), (5, 2)], G3)
    back.pts([(3, 3), (4, 3)], G1)

    for side in ("left", "right"):
        f = faces[side]
        f.rect(1, 1, 3, 1, G1)
        f.pts([(2, 0)], G2)
    faces["top"].rect(3, 3, 4, 4, D0)


def draw_chestplate(img, rng):
    body = body_faces(img)
    for f in body.values():
        f.fill_noise(rng)

    front = body["front"]
    # Central upper glow column.
    front.rect(3, 0, 4, 3, G2)
    front.rect(3, 0, 3, 1, G3)
    # U-shaped glowing frame: vertical bars, shoulders into the middle, bright base.
    front.rect(0, 4, 1, 10, G2)
    front.rect(6, 4, 7, 10, G2)
    front.pts([(2, 3), (5, 3)], G2)
    front.pts([(1, 3), (6, 3)], G1)
    front.pts([(3, 4), (4, 4)], G1)
    front.rect(0, 10, 1, 10, G3)
    front.rect(6, 10, 7, 10, G3)
    # Dark chest core.
    front.rect(2, 5, 5, 10, D2)
    front.rect(3, 6, 4, 9, D1)

    back = body["back"]
    # Scattered glow dots with a ring pattern around the spine.
    back.pts([(2, 1), (5, 1)], G2)
    back.pts([(1, 3), (2, 3), (1, 4), (2, 5), (5, 3), (6, 3), (6, 4), (5, 5)], G2)
    back.pts([(1, 4), (6, 4)], G1)
    back.pts([(3, 5), (4, 5)], G1)
    back.pts([(3, 8), (4, 8)], D3)

    # Shoulder pieces.
    arms = arm_faces(img)
    for f in arms.values():
        f.fill_noise(rng)
    # Diagonal glow strips on the shoulders (outer face + front face).
    arms["right"].pts([(3, 1), (2, 2), (1, 3), (0, 4)], G3)
    arms["right"].pts([(3, 2), (2, 3), (1, 4)], G1)
    arms["left"].pts([(0, 1), (1, 2), (2, 3), (3, 4)], G3)
    arms["left"].pts([(0, 2), (1, 3), (2, 4)], G1)
    arms["front"].pts([(3, 1), (2, 2), (1, 3)], G2)
    arms["back"].pts([(0, 1), (1, 2), (2, 3)], G2)


def draw_boots(img, rng):
    legs = leg_faces(img)
    for f in legs.values():
        f.fill_noise(rng)
    for key in ("front", "right", "left", "back"):
        f = legs[key]
        # Glowing cuff at the top of the boot and a bright sole line.
        f.rect(0, 8, 3, 8, G2)
        f.rect(0, 9, 3, 9, G1)
        f.rect(0, 11, 3, 11, G3)
    legs["front"].rect(0, 8, 3, 8, G3)
    legs["back"].rect(0, 8, 3, 8, D2)
    legs["back"].pts([(0, 11), (1, 11), (2, 11), (3, 11)], G2)


def draw_leggings(img, rng):
    legs = leg_faces(img)
    for f in legs.values():
        f.fill_noise(rng)
    body = body_faces(img)
    for f in body.values():
        f.fill_noise(rng)
    for key in ("front", "right", "left"):
        f = legs[key]
        f.rect(0, 7, 3, 8, G2)  # wide glowing band across both thighs
        f.rect(0, 7, 3, 7, G3)
    legs["front"].pts([(1, 2), (2, 2)], D3)
    legs["back"].pts([(1, 3), (2, 7)], G2)
    legs["back"].pts([(2, 3), (1, 7)], G1)
    for key in ("front", "left", "right"):
        body[key].rect(0, 11, body[key].w - 1, 11, G1)


def main():
    layer1, rng1 = new_layer(11)
    draw_helmet(layer1, rng1)
    draw_chestplate(layer1, rng1)
    draw_boots(layer1, rng1)

    layer2, rng2 = new_layer(22)
    draw_leggings(layer2, rng2)

    for subdir, img in (("humanoid", layer1), ("humanoid_leggings", layer2)):
        out = BASE / subdir / "obsidian.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        img.save(out)
        print("wrote", out)


if __name__ == "__main__":
    main()
