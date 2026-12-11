#!/usr/bin/env python3
"""Auditoria de geometria y texturas para las 5 armaduras originales de Medieval Winter."""
import json
import sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "ready-to-use/resources/assets/medieval_winter"
SETS = ["fur_winter", "lined_iron", "arctic_iron", "arctic_parka", "white_arctic"]

EXPECTED_PIVOTS = {
    "armorHead": [0, 24, 0],
    "armorBody": [0, 24, 0],
    "armorRightArm": [-5, 22, 0],
    "armorLeftArm": [5, 22, 0],
    "armorRightLeg": [-2, 12, 0],
    "armorLeftLeg": [2, 12, 0],
    "armorRightBoot": [-2, 12, 0],
    "armorLeftBoot": [2, 12, 0],
}
FACES = ("north", "south", "east", "west", "up", "down")


def cube_faces(cube):
    x0, y0, z0 = cube["origin"]
    sx, sy, sz = cube["size"]
    x1, y1, z1 = x0 + sx, y0 + sy, z0 + sz
    return {
        "west":  ("x", x0, -1, (y0, y1, z0, z1)),
        "east":  ("x", x1, +1, (y0, y1, z0, z1)),
        "down":  ("y", y0, -1, (x0, x1, z0, z1)),
        "up":    ("y", y1, +1, (x0, x1, z0, z1)),
        "north": ("z", z0, -1, (x0, x1, y0, y1)),
        "south": ("z", z1, +1, (x0, x1, y0, y1)),
    }


def overlap_2d(r1, r2, eps=0.01):
    a0, a1, b0, b1 = r1
    c0, c1, d0, d1 = r2
    return (min(a1, c1) - max(a0, c0)) > eps and (min(b1, d1) - max(b0, d0)) > eps


def main():
    total_errors = 0
    for name in SETS:
        geo = json.loads((ASSETS / "geo/armor" / f"{name}.geo.json").read_text())["minecraft:geometry"][0]
        img = Image.open(ASSETS / "textures/armor" / f"{name}.png").convert("RGBA")
        iw, ih = img.size
        bones = {b["name"]: b for b in geo["bones"]}

        for bname, piv in EXPECTED_PIVOTS.items():
            if bname not in bones or bones[bname].get("pivot") != piv:
                print(f"[ERROR] {name}: bone/pivot invalid for {bname}")
                total_errors += 1

        recs = []
        uv_errs = 0
        for b in geo["bones"]:
            for idx, c in enumerate(b.get("cubes", [])):
                uv = c.get("uv", {})
                for f in FACES:
                    if f not in uv:
                        uv_errs += 1
                        continue
                    u, v = uv[f]["uv"]
                    us, vs = uv[f]["uv_size"]
                    if us == 0 or vs == 0:
                        uv_errs += 1
                        continue
                    u0, u1 = sorted([int(round(u)), int(round(u + us))])
                    v0, v1 = sorted([int(round(v)), int(round(v + vs))])
                    if u0 < 0 or v0 < 0 or u1 > iw or v1 > ih:
                        uv_errs += 1
                        continue
                    alphas = [img.getpixel((px, py))[3] for py in range(v0, v1) for px in range(u0, u1)]
                    if alphas and (sum(1 for a in alphas if a < 250) / len(alphas)) > 0.0:
                        uv_errs += 1
                for fn, (ax, pos, norm, rect) in cube_faces(c).items():
                    recs.append((b["name"], idx, fn, ax, pos, norm, rect))

        zf_same = 0
        zf_opp = 0
        for i in range(len(recs)):
            b1, i1, f1, ax1, p1, n1, r1 = recs[i]
            for j in range(i + 1, len(recs)):
                b2, i2, f2, ax2, p2, n2, r2 = recs[j]
                if ax1 == ax2 and abs(p1 - p2) < 0.015 and overlap_2d(r1, r2):
                    if n1 == n2:
                        zf_same += 1
                    elif b1 != b2 and n1 == -n2:
                        zf_opp += 1

        total_errors += uv_errs + zf_same + zf_opp
        cube_count = sum(len(b.get("cubes", [])) for b in geo["bones"])
        print(f"{name:14s}: cubes={cube_count:3d} | uv_err={uv_errs} | zf_same={zf_same} | zf_opp={zf_opp}")

    if total_errors > 0:
        sys.exit(1)
    print("ALL 5 ARMORS PASSED AUDIT WITH 0 ERRORS.")


if __name__ == "__main__":
    main()
