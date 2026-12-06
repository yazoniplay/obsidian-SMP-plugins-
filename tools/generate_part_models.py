"""Generates the 3D attachment models (helmet horns/crest, shoulder crystals) and their texture.

Run from the repository root:
    python3 tools/generate_part_models.py

Models are authored in item-model space (16 units = 1 block). Each model is centred on (8, 8, 8),
which the plugin pins to the player's head centre (head part) or chest centre (chest part).
Reference geometry: head box spans x/z 4..12, y 4..12; torso spans x 4..12, y 2..14; arms span
x 0..4 and 12..16 around the torso.
"""

import json
import random
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent / "resourcepack/assets/obsidiansmp"

D = [(14, 10, 24, 255), (24, 16, 40, 255), (24, 16, 40, 255), (36, 25, 58, 255), (52, 36, 80, 255)]
G1 = (170, 100, 235, 255)
G2 = (205, 140, 245, 255)
G3 = (240, 184, 248, 255)

ALLOWED_ANGLES = {-45, -22.5, 0, 22.5, 45}


def make_texture():
    """16x16: left half dark obsidian, right half dark with scattered glow pixels."""
    rng = random.Random(7)
    img = Image.new("RGBA", (16, 16))
    for y in range(16):
        for x in range(16):
            img.putpixel((x, y), rng.choice(D))
    glow = [(9, 1, G2), (12, 2, G3), (10, 4, G1), (14, 5, G2), (9, 7, G3), (13, 8, G1),
            (11, 10, G2), (15, 11, G3), (9, 12, G1), (12, 14, G2), (10, 15, G3)]
    for x, y, color in glow:
        img.putpixel((x, y), color)
    return img


def element(frm, to, rotation=None, glow=False):
    """One cube. Side faces sample a dark patch; the front face samples the glowing half."""
    size = [abs(to[i] - frm[i]) for i in range(3)]
    gx = 8 if glow else 0

    def uv(w, h):
        w = min(max(round(w), 1), 8)
        h = min(max(round(h), 1), 16)
        return [gx, 0, gx + w, h]

    faces = {
        "north": {"uv": uv(size[0], size[1]), "texture": "#t"},
        "south": {"uv": uv(size[0], size[1]), "texture": "#t"},
        "east": {"uv": uv(size[2], size[1]), "texture": "#t"},
        "west": {"uv": uv(size[2], size[1]), "texture": "#t"},
        "up": {"uv": uv(size[0], size[2]), "texture": "#t"},
        "down": {"uv": uv(size[0], size[2]), "texture": "#t"},
    }
    data = {"from": list(frm), "to": list(to), "faces": faces}
    if rotation:
        axis, angle, origin = rotation
        assert angle in ALLOWED_ANGLES, angle
        data["rotation"] = {"angle": angle, "axis": axis, "origin": list(origin)}
    return data


def mirror(el):
    """Mirror an element across the x = 8 plane."""
    frm, to = el["from"], el["to"]
    out = {
        "from": [16 - to[0], frm[1], frm[2]],
        "to": [16 - frm[0], to[1], to[2]],
        "faces": el["faces"],
    }
    if "rotation" in el:
        r = el["rotation"]
        # Reflecting across x flips rotation about the y and z axes, not x.
        angle = r["angle"] if r["axis"] == "x" else -r["angle"]
        out["rotation"] = {"angle": angle, "axis": r["axis"],
                           "origin": [16 - r["origin"][0], r["origin"][1], r["origin"][2]]}
    return out


def with_mirror(elements):
    return elements + [mirror(e) for e in elements]


def head_part():
    horns = [
        element([2.5, 10, 6.5], [4.5, 13, 9.5]),
        element([1.5, 12.5, 7], [3.5, 15.5, 9], glow=True),
        element([1, 15, 7.5], [2.5, 17.5, 8.5]),
        # Short forward brow horn
        element([3, 10.5, 3], [5, 12.5, 5]),
    ]
    elements = with_mirror(horns)
    elements += [
        element([7, 12.1, 3.5], [9, 13.6, 12.5], glow=True),   # crest ridge
        element([6.5, 10, 12], [9.5, 14, 13.5]),               # back plate
        element([7.2, 13.6, 10], [8.8, 15.8, 12]),             # crest tip
    ]
    return elements


def chest_part():
    crystals = [
        element([-1, 14, 6.5], [2, 19, 9.5], ("z", 22.5, [0.5, 14, 8]), glow=True),
        element([2, 14, 5], [4.5, 18, 8], ("z", 22.5, [3, 14, 6.5])),
        element([0.5, 13.5, 10], [3, 16, 14], ("x", 22.5, [1.5, 14, 10])),
        element([0.5, 13.5, 2], [3, 16.5, 5.5], ("x", -22.5, [1.5, 14, 5.5]), glow=True),
        element([-3, 10.5, 7], [0, 12.5, 9], ("z", 45, [0, 11.5, 8])),
        element([-2.5, 13, 5], [-0.5, 15.5, 7], ("z", 22.5, [-1.5, 13, 6])),
    ]
    return with_mirror(crystals)


def write_model(name, elements):
    path = ROOT / "models/part" / f"{name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    model = {
        "textures": {"t": "obsidiansmp:item/part_crystal", "particle": "obsidiansmp:item/part_crystal"},
        "elements": elements,
    }
    for el in elements:
        for value in el["from"] + el["to"]:
            assert -16 <= value <= 32, (name, value)
    path.write_text(json.dumps(model, indent=2) + "\n")

    item_path = ROOT / "items" / f"part_{name}.json"
    item_path.write_text(json.dumps(
        {"model": {"type": "minecraft:model", "model": f"obsidiansmp:part/{name}"}}, indent=2) + "\n")
    print("wrote", path)


def main():
    tex = ROOT / "textures/item/part_crystal.png"
    tex.parent.mkdir(parents=True, exist_ok=True)
    make_texture().save(tex)
    write_model("head", head_part())
    write_model("chest", chest_part())


if __name__ == "__main__":
    main()
