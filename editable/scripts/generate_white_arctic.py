import json
import math
import os
from PIL import Image

BASE = "artifacts/file_generation/ttl=63d/intermediate/work/medieval_winter/src/main"
ASSETS = f"{BASE}/resources/assets/medieval_winter"
DATA = f"{BASE}/resources/data/medieval_winter"

# ---------------------------------------------------------
# 1. Skyline / Shelf UV Atlas Allocator (128x128)
# ---------------------------------------------------------
class UVAtlas:
    def __init__(self, w=128, h=128):
        self.w = w
        self.h = h
        self.x = 0
        self.y = 0
        self.row_h = 0
        self.regions = []

    def alloc(self, pw, ph, tag):
        pw = max(2, int(math.ceil(pw)))
        ph = max(2, int(math.ceil(ph)))
        if self.x + pw > self.w:
            self.x = 0
            self.y += self.row_h + 1
            self.row_h = 0
        if self.y + ph > self.h:
            raise RuntimeError(f"UV Atlas overflow at {tag}: y={self.y}, ph={ph}")
        u, v = self.x, self.y
        self.x += pw + 1
        self.row_h = max(self.row_h, ph)
        self.regions.append((u, v, pw, ph, tag))
        return u, v, pw, ph

atlas = UVAtlas(128, 128)

def make_cube(origin, size, face_tags, scale_uv=1.0, min_px=2, max_px=20):
    sx, sy, sz = size
    dims = {
        "north": (sx, sy),
        "south": (sx, sy),
        "west":  (sz, sy),
        "east":  (sz, sy),
        "up":    (sx, sz),
        "down":  (sx, sz),
    }
    uv_dict = {}
    for fname, (fw, fh) in dims.items():
        tag = face_tags.get(fname, face_tags.get("default", "white_coat"))
        pw = max(min_px, min(max_px, int(round(fw * scale_uv))))
        ph = max(min_px, min(max_px, int(round(fh * scale_uv))))
        u, v, aw, ah = atlas.alloc(pw, ph, tag)
        uv_dict[fname] = {"uv": [u, v], "uv_size": [aw, ah]}
    return {
        "origin": [round(origin[0], 3), round(origin[1], 3), round(origin[2], 3)],
        "size": [round(size[0], 3), round(size[1], 3), round(size[2], 3)],
        "uv": uv_dict
    }

# ---------------------------------------------------------
# 2. High-Craft 3D Geometry (8 Standard Bones & Pivots)
# ---------------------------------------------------------
# Eye strip: y = 26.15 .. 28.60 -> Hood crown >= 28.65, Neck gaiter <= 26.10
head_cubes = [
    # Tailored snow-white wool hood crown (above y=28.65)
    make_cube([-4.70, 28.65, -4.75], [9.40, 4.20, 9.50], {"default": "white_coat"}, scale_uv=0.95),
    # Folded hood peak & rear seam
    make_cube([-3.60, 32.85, -3.70], [7.20, 0.70, 7.90], {"default": "white_coat"}, scale_uv=0.80),
    # Hood back wall & folded hood drape
    make_cube([-4.70, 24.30, 4.05], [9.40, 4.35, 0.85], {"default": "white_coat"}, scale_uv=0.95),
    make_cube([-3.50, 25.10, 4.90], [7.00, 5.10, 0.60], {"default": "white_coat_trim"}, scale_uv=0.80),
    # Side hood walls
    make_cube([-4.95, 24.30, -4.35], [0.85, 4.35, 8.40], {"default": "white_coat"}, scale_uv=0.75),
    make_cube([4.10, 24.30, -4.35], [0.85, 4.35, 8.40], {"default": "white_coat"}, scale_uv=0.75),
    # Plush polar-fox fur ruff framing the face (strictly clear of y=26.15..28.60!)
    make_cube([-4.90, 28.60, -5.50], [9.80, 1.45, 0.95], {"default": "polar_fur"}, scale_uv=0.95),
    make_cube([-5.25, 25.00, -5.30], [1.15, 3.60, 0.95], {"default": "polar_fur"}, scale_uv=0.75),
    make_cube([4.10, 25.00, -5.30], [1.15, 3.60, 0.95], {"default": "polar_fur"}, scale_uv=0.75),
    # Lower fur & white-wool neck gaiter + leather cinch band (below y=26.10)
    make_cube([-4.40, 23.85, -4.65], [8.80, 2.25, 8.60], {"default": "polar_fur"}, scale_uv=0.75),
    make_cube([-4.65, 23.95, -4.80], [9.30, 0.55, 0.35], {"default": "dark_leather"}, scale_uv=0.70),
]

body_cubes = [
    # Inner cream-white wool thermal tunic
    make_cube([-4.25, 12.00, -2.28], [8.50, 12.25, 4.56], {"default": "white_coat"}, scale_uv=0.95),
    # Tailored outer snow-white greatcoat (clean vertical panels & back yoke)
    make_cube([-4.60, 12.35, -2.75], [9.20, 11.45, 5.50], {
        "north": "coat_front_panel",
        "south": "coat_back_panel",
        "default": "white_coat"
    }, scale_uv=1.25),
    # Central fur-trimmed placket with dark-leather lacing & bone/pewter clasps
    make_cube([-1.35, 12.40, -3.18], [2.70, 10.10, 0.43], {"north": "fur_lacing_placket", "default": "polar_fur"}, scale_uv=1.40, min_px=4),
    # Plush Polar-Fox Fur Shoulder Capelet & Collar (2 stepped levels)
    make_cube([-4.95, 20.85, -3.10], [9.90, 3.15, 6.20], {"default": "polar_fur"}, scale_uv=0.95),
    make_cube([-4.55, 24.00, -2.80], [9.10, 0.95, 5.60], {"default": "polar_fur"}, scale_uv=0.85),
    # Dark-chestnut leather belt + pewter buckle + hanging strap + side pouch
    make_cube([-4.90, 13.55, -3.05], [9.80, 1.35, 6.10], {"default": "dark_leather"}, scale_uv=0.85),
    make_cube([-1.00, 13.40, -3.38], [2.00, 1.65, 0.33], {"north": "pewter_buckle", "default": "pewter_trim"}, scale_uv=1.00),
    make_cube([1.20, 11.75, -3.22], [0.85, 1.80, 0.22], {"default": "dark_leather"}, scale_uv=0.80),
    make_cube([4.60, 12.35, -1.35], [0.80, 2.50, 2.70], {"default": "dark_leather"}, scale_uv=0.75),
    make_cube([4.65, 14.15, -1.45], [0.85, 0.65, 2.90], {"default": "polar_fur"}, scale_uv=0.75),
    # Plush white fur coat hem
    make_cube([-4.80, 11.70, -2.95], [9.60, 1.00, 5.90], {"default": "polar_fur"}, scale_uv=0.85),
]

def make_arm_cubes(is_left):
    x_in = 4.00 if is_left else -8.50
    x_p1 = 3.70 if is_left else -8.90
    x_p2 = 3.90 if is_left else -8.70
    x_cuff = 3.85 if is_left else -8.70
    x_strap = 3.80 if is_left else -8.75
    return [
        # Tailored snow-white parka sleeve
        make_cube([x_in, 13.00, -2.45], [4.50, 11.15, 4.90], {"default": "white_coat"}, scale_uv=0.75),
        # 2-tier Arctic shoulder cap: white wool cap + plush polar fur rim
        make_cube([x_p1, 22.05, -2.85], [5.20, 2.25, 5.70], {"default": "white_coat_trim"}, scale_uv=0.70),
        make_cube([x_p2, 20.65, -2.95], [5.00, 1.40, 5.90], {"default": "polar_fur"}, scale_uv=0.70),
        # Plush white fur forearm cuff
        make_cube([x_cuff, 15.20, -2.80], [4.85, 1.65, 5.60], {"default": "polar_fur"}, scale_uv=0.70),
        # Dark-leather wrist strap
        make_cube([x_strap, 13.75, -2.82], [4.95, 0.70, 5.64], {"default": "dark_leather"}, scale_uv=0.70),
        # Insulated winter mittens (white wool + leather palm)
        make_cube([x_in - 0.15, 11.80, -2.60], [4.80, 3.40, 5.20], {"default": "mitten_wool"}, scale_uv=0.70),
    ]

def make_leg_cubes(is_left):
    x_trouser = 0.06 if is_left else -4.20
    x_skirt_f = 0.12 if is_left else -4.45
    x_skirt_s = 4.30 if is_left else -4.72
    x_trim = 0.08 if is_left else -0.60
    return [
        # Insulated pale-silver/white wool trousers
        make_cube([x_trouser, 3.60, -2.35], [4.14, 8.60, 4.70], {"default": "trouser_wool"}, scale_uv=0.68),
        # Tailored split white parka skirt (front & back)
        make_cube([x_skirt_f, 5.60, -2.75], [4.33, 6.45, 0.40], {"default": "white_coat"}, scale_uv=0.72),
        make_cube([x_skirt_f, 5.60, 2.35], [4.33, 6.45, 0.40], {"default": "white_coat"}, scale_uv=0.72),
        # Side skirt panel
        make_cube([x_skirt_s, 5.65, -2.30], [0.42, 6.35, 4.60], {"default": "white_coat"}, scale_uv=0.70),
        # Crisp dark-leather vertical trim along front coat split
        make_cube([x_trim, 5.66, -2.88], [0.52, 6.32, 0.15], {"default": "dark_leather"}, scale_uv=0.70),
        # Plush white fur skirt hem
        make_cube([x_skirt_f - (0.05 if is_left else 0.12), 4.70, -2.92], [4.50, 0.90, 5.84], {"default": "polar_fur"}, scale_uv=0.70),
    ]

def make_boot_cubes(is_left):
    x_boot = 0.04 if is_left else -4.64
    x_cuff = 0.02 if is_left else -4.82
    x_strap = 0.03 if is_left else -4.76
    x_sole = 0.04 if is_left else -4.68
    return [
        # Upper plush polar fur mukluk cuff
        make_cube([x_cuff, 5.05, -2.95], [4.80, 1.45, 5.90], {"default": "polar_fur"}, scale_uv=0.70),
        # Snow-white insulated boot shaft
        make_cube([x_boot, 1.85, -2.75], [4.60, 3.20, 5.50], {"default": "white_coat"}, scale_uv=0.70),
        # Two crisp dark-leather buckled straps around shin
        make_cube([x_strap, 3.85, -2.90], [4.73, 0.60, 5.80], {"default": "dark_leather"}, scale_uv=0.70),
        make_cube([x_strap, 2.35, -2.90], [4.73, 0.60, 5.80], {"default": "dark_leather"}, scale_uv=0.70),
        # Grounded dark-leather lower boot foot & toe box
        make_cube([x_boot, 0.70, -3.35], [4.60, 1.15, 6.20], {"default": "dark_leather"}, scale_uv=0.70),
        # Thick treaded leather sole
        make_cube([x_sole, -0.30, -3.45], [4.64, 1.00, 6.35], {"default": "dark_sole"}, scale_uv=0.70),
    ]

geo_obj = {
    "format_version": "1.12.0",
    "minecraft:geometry": [
        {
            "description": {
                "identifier": "geometry.white_arctic",
                "texture_width": 128,
                "texture_height": 128,
                "visible_bounds_width": 2.5,
                "visible_bounds_height": 3.5,
                "visible_bounds_offset": [0, 1.5, 0]
            },
            "bones": [
                {"name": "armorHead", "pivot": [0, 24, 0], "cubes": head_cubes},
                {"name": "armorBody", "pivot": [0, 24, 0], "cubes": body_cubes},
                {"name": "armorRightArm", "pivot": [-5, 22, 0], "cubes": make_arm_cubes(False)},
                {"name": "armorLeftArm", "pivot": [5, 22, 0], "cubes": make_arm_cubes(True)},
                {"name": "armorRightLeg", "pivot": [-2, 12, 0], "cubes": make_leg_cubes(False)},
                {"name": "armorLeftLeg", "pivot": [2, 12, 0], "cubes": make_leg_cubes(True)},
                {"name": "armorRightBoot", "pivot": [-2, 12, 0], "cubes": make_boot_cubes(False)},
                {"name": "armorLeftBoot", "pivot": [2, 12, 0], "cubes": make_boot_cubes(True)},
            ]
        }
    ]
}

with open(f"{ASSETS}/geo/armor/white_arctic.geo.json", "w") as f:
    json.dump(geo_obj, f, indent=2)

print(f"White Arctic v2 UV atlas used up to y={atlas.y + atlas.row_h}/128, regions={len(atlas.regions)}")

# ---------------------------------------------------------
# 3. Paint 128x128 Painterly Texture (Clean, Crisp, Low-Noise)
# ---------------------------------------------------------
img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
px = img.load()

PALETTES = {
    "white_coat":        [(236, 239, 244), (250, 251, 254), (206, 212, 222), (176, 184, 198)],
    "coat_front_panel":  [(238, 241, 246), (251, 252, 254), (208, 214, 224), (176, 184, 198)],
    "coat_back_panel":   [(234, 237, 243), (249, 251, 254), (204, 210, 220), (172, 180, 194)],
    "white_coat_trim":   [(224, 228, 235), (244, 246, 250), (188, 196, 208), (158, 168, 182)],
    "trouser_wool":      [(216, 220, 228), (236, 240, 246), (178, 184, 196), (148, 156, 170)],
    "mitten_wool":       [(230, 234, 240), (248, 250, 253), (190, 198, 210), (140, 102, 74)],
    "polar_fur":         [(242, 240, 235), (254, 253, 250), (212, 208, 198), (182, 176, 166)],
    "fur_lacing_placket":[(242, 240, 235), (254, 253, 250), (210, 205, 195), (176, 170, 160)],
    "dark_leather":      [(98, 66, 44),   (134, 94, 64),   (68, 44, 28),    (44, 28, 18)],
    "dark_sole":         [(66, 44, 30),   (92, 62, 42),    (44, 28, 18),    (30, 18, 12)],
    "pewter_trim":       [(182, 190, 202), (228, 234, 244), (114, 122, 134), (82, 90, 102)],
    "pewter_buckle":     [(182, 190, 202), (238, 244, 252), (108, 116, 128), (74, 82, 94)],
}

for (u, v, pw, ph, tag) in atlas.regions:
    pal = PALETTES.get(tag, PALETTES["white_coat"])
    c_mid, c_hi, c_sh, c_ao = pal[0], pal[1], pal[2], pal[3]
    for dy_p in range(ph):
        for dx_p in range(pw):
            nx = dx_p / max(1, pw - 1)
            ny = dy_p / max(1, ph - 1)

            if tag in ("coat_front_panel", "coat_back_panel", "white_coat", "white_coat_trim"):
                # Tailored HD wool coat with subtle Nordic border stitching, fold creases & fine weave
                if dy_p == ph - 1:
                    col = c_ao
                elif dx_p == 0 or dx_p == pw - 1:
                    col = c_sh
                elif dy_p == 0:
                    col = c_hi
                elif dy_p == ph - 2 and pw >= 5 and (dx_p % 2 == 0):
                    col = (182, 192, 208)  # fine Nordic hem embroidery tick
                elif tag == "coat_back_panel" and (abs(nx - 0.5) < 0.06 or (abs(ny - 0.30) < 0.05)):
                    col = c_sh if abs(nx - 0.5) < 0.06 else c_ao  # back yoke seam & center pleat
                elif tag == "coat_front_panel" and (abs(nx - 0.22) < 0.06 or abs(nx - 0.78) < 0.06):
                    col = c_sh if dy_p % 2 == 0 else c_mid  # tailored princess-seam stitching
                elif (ny > 0.68 and abs(nx - 0.5) > 0.15 and (dx_p + dy_p) % 5 == 0):
                    col = c_sh  # soft waist fold creases above belt
                elif (dx_p + dy_p) % 4 == 0 and ny < 0.70:
                    col = c_hi
                elif (dx_p * 3 + dy_p * 5) % 13 == 0:
                    col = c_sh
                else:
                    col = c_mid
            elif tag == "fur_lacing_placket":
                # Plush fur center placket with crisp dark-leather piping, X-lacing & bone/pewter clasps
                col = c_hi if (dx_p + dy_p) % 3 == 0 else c_mid
                if dx_p == 0 or dx_p == pw - 1:
                    col = (88, 58, 38)
                elif (dx_p == 1 or dx_p == pw - 2) and dy_p % 2 == 0:
                    col = (156, 114, 78)  # fine leather edge stitch
                for ty_pos in (0.14, 0.35, 0.56, 0.77):
                    if abs(ny - ty_pos) < 0.055 and 0.16 <= nx <= 0.84:
                        col = (242, 232, 206) if (0.30 <= nx <= 0.70) else (98, 66, 44)
            elif tag == "polar_fur":
                # Rich, layered painterly fur locks with soft V-tuft depth
                tuft = (dx_p + (dy_p // 2) * 2) % 4
                if dy_p == ph - 1:
                    col = c_ao
                elif (dy_p == ph - 2 and (dx_p % 2 == 1)) or (tuft == 3 and dy_p % 2 == 1):
                    col = c_sh
                elif ny < 0.28 or (tuft == 0 and ny < 0.75):
                    col = c_hi
                elif (dx_p * 5 + dy_p * 3) % 11 == 0:
                    col = c_sh
                else:
                    col = c_mid
            elif tag == "mitten_wool":
                if ny > 0.58:
                    col = c_ao if (dy_p == ph - 1 or dx_p % 3 == 0) else (126, 86, 58)  # stitched leather palm
                elif dy_p == 0:
                    col = c_hi
                elif (dx_p + dy_p) % 4 == 0:
                    col = c_hi
                else:
                    col = c_mid
            elif tag == "dark_leather":
                if dy_p == ph - 1:
                    col = c_ao
                elif dy_p == 0:
                    col = c_hi
                elif (dy_p == 1 or dy_p == ph - 2) and pw >= 5 and (dx_p % 2 == 0):
                    col = (156, 114, 78)  # crisp light-tan saddle stitching
                elif (dx_p + dy_p * 2) % 7 == 0:
                    col = c_sh
                else:
                    col = c_mid
            elif tag == "pewter_buckle":
                is_outer = (dx_p == 0 or dx_p == pw - 1 or dy_p == 0 or dy_p == ph - 1)
                col = c_hi if (is_outer and (dx_p == 0 or dy_p == 0)) else (c_sh if is_outer else c_ao)
            else:
                col = c_ao if dy_p == ph - 1 else (c_hi if ny < 0.25 else c_mid)

            px[u + dx_p, v + dy_p] = (*col, 255)

img.save(f"{ASSETS}/textures/armor/white_arctic.png")

# ---------------------------------------------------------
# 4. Crisp 16x16 Icons matching the exact new palette
# ---------------------------------------------------------
W_L = (250, 251, 254, 255)
W_M = (234, 237, 243, 255)
W_D = (196, 202, 214, 255)
FUR = (254, 253, 250, 255)
LTH = (98, 66, 44, 255)
LTH_D = (66, 42, 26, 255)
PEW = (212, 220, 232, 255)

def save_icon(piece, grid_fn):
    ic = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    ipx = ic.load()
    grid_fn(ipx)
    ic.save(f"{ASSETS}/textures/item/white_arctic_{piece}.png")

def draw_helmet(ipx):
    for y in range(3, 13):
        for x in range(3, 13):
            if y == 3 and (x in (3, 12)): continue
            ipx[x, y] = W_L if y < 6 else (W_D if y > 10 else W_M)
    for y in range(6, 10):
        for x in range(5, 11):
            ipx[x, y] = (0, 0, 0, 0)
    for x in range(4, 12):
        ipx[x, 5] = FUR
        ipx[x, 11] = FUR
    for y in range(6, 11):
        ipx[4, y] = FUR
        ipx[11, y] = FUR
    for x in range(5, 11):
        ipx[x, 12] = LTH

def draw_chestplate(ipx):
    for y in range(2, 14):
        for x in range(2, 14):
            if y < 4 and 6 <= x <= 9: continue
            if y > 7 and (x < 4 or x > 11): continue
            ipx[x, y] = W_L if y < 5 else (W_D if y == 13 else W_M)
    for x in range(3, 13):
        ipx[x, 3] = FUR
        ipx[x, 4] = FUR
    for x in range(4, 12):
        ipx[x, 10] = LTH
        ipx[x, 13] = FUR
    ipx[7, 10] = PEW; ipx[8, 10] = PEW
    for y in (5, 7, 9):
        ipx[7, y] = LTH; ipx[8, y] = PEW

def draw_leggings(ipx):
    for y in range(2, 14):
        for x in range(3, 13):
            if y > 6 and 7 <= x <= 8: continue
            ipx[x, y] = W_L if y < 5 else (W_D if y == 13 else W_M)
    for x in range(3, 13):
        ipx[x, 2] = LTH
    for x in range(3, 7):
        ipx[x, 13] = FUR
    for x in range(9, 13):
        ipx[x, 13] = FUR

def draw_boots(ipx):
    for side_x in (2, 9):
        for y in range(4, 11):
            for x in range(side_x, side_x + 4):
                ipx[x, y] = FUR if y < 6 else W_M
        for y in range(11, 13):
            for x in range(side_x, side_x + 4):
                ipx[x, y] = LTH_D if y == 12 else LTH
        ipx[side_x + (-1 if side_x == 2 else 4), 12] = LTH_D
        for x in range(side_x, side_x + 4):
            ipx[x, 8] = LTH

save_icon("helmet", draw_helmet)
save_icon("chestplate", draw_chestplate)
save_icon("leggings", draw_leggings)
save_icon("boots", draw_boots)
print("Generated high-craft White Arctic v2!")
