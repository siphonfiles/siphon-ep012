"""Ep. 012: pick the accepted Z-Image stills from the renders branch, apply the CPU fixes
(chat content on camera-facing blank phone screens, blurred portraits), and write
illustrations/ep012/img/<id>.jpg (2048x1152) + <id>_depth.png (8-bit 1024x576, blurred) + lights.json.
Usage: python scripts/ep012_prep_images.py <renders_illustrations_dir>"""
import os, sys, json, glob
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))
from ep012_screen_content import apply as screen

R = sys.argv[1]
OUT = "illustrations/ep012/img"; os.makedirs(OUT, exist_ok=True)
# latest run wins for each id; rejected runs listed here
REJECT = {"run-1/b1_friend_coat", "run-1/c6_friend_kitchen", "run-1/c1_daughter_baby_door", "run-1/c2_grandma_baby",
          "run-1/c6b_rattle", "run-1/d6_empty_sunday_chair", "run-1/b9_torn_ticket", "run-1/c4_bank_card",
          "run-1/d2_form_pulled_back", "run-1/b10_morning_coffee", "run-2/e2_phone_to_chest_away",
          "run-3/c2_grandma_baby", "run-4/b10_morning_coffee",
          "run-5/c2_grandma_baby", "run-5/b10b_morning_coffee"}
SCREENS = {"a5_glasses_and_phone": {}, "b6_christmas_phone": {"full": 1}, "c8_gold_coins": {"full": 1},
           "e6_phone_vibrating": {"full": 1}, "e2_phone_to_chest_away": {"full": 1},
           "f3_calculator_bills": {"pt": (1360, 690), "full": 1, "thr": (140, 95)},
           "a6_night_glow": {}, "b6c_back_to_phone": {}, "c5_glow_on_hair": {},
           "o3_chair_dark": {}, "g3_rain_brick_wall": {}, "h3_head_bowed": {}, "h2_boy_armrest": {}, "c2b_grandma_baby": {"full": 1}, "b2_phone_to_chest": {}}
BLUR = {"a1_doorway_daughter": (630, 560, 790, 760), "e1_daughter_photos": (410, 470, 700, 830), "f5b_chair_alone": [(880, 0, 1470, 400), (875, 20, 1035, 215), (1290, 55, 1460, 255), (975, 265, 1115, 395), (1190, 245, 1300, 375)]}
# from run 6 (photoreal, faces visible): the old screen fixes and face blurs no longer apply
NEW_RUN = 6
SCREENS6 = {}
BLUR6 = {}
# crops (x0, y0, x1, y1) of the generated Daniel photos shown on the phone
DANIEL = {"daniel_profile": ("daniel_profile_sq", (400, 0, 1300, 900)), "daniel_rig_photo": ("daniel_rig_photo_4x3", None)}
# run-12: chosen fixes saved under _v1 names
RENAME12 = {"a2_two_cups_v1": "a2_two_cups", "b6r_ruth_joy_v1": "b6r_ruth_joy", "g3b_ruth_window_rain_v1": "g3b_ruth_window_rain"}
src = {}
srun = {}
for run in sorted(glob.glob(os.path.join(R, "run-*")), key=lambda p: int(p.rsplit("-", 1)[1])):
    rn = os.path.basename(run)
    for f in sorted(os.listdir(run)):
        if f.endswith(".png") and f"{rn}/{f[:-4]}" not in REJECT:
            if f[:-4].endswith(("_v1", "_v2")) and f[:-4] not in RENAME12: continue
            kk = RENAME12.get(f[:-4], f[:-4])
            src[kk] = os.path.join(run, f)
            srun[kk] = int(rn.split("-")[1])

def blur(im, box):
    # strong soft blur inside a feathered ellipse: the face is unreadable, with no hard edge
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    pad = max(w, h) // 2
    X0, Y0 = max(0, x0 - pad), max(0, y0 - pad)
    X1, Y1 = min(im.shape[1], x1 + pad), min(im.shape[0], y1 + pad)
    r = im[Y0:Y1, X0:X1]
    s = cv2.resize(r, (max(1, (X1 - X0) // 10), max(1, (Y1 - Y0) // 10)), interpolation=cv2.INTER_AREA)
    s = cv2.GaussianBlur(s, (0, 0), 2.5)
    b = cv2.resize(s, (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_CUBIC)
    m = np.zeros(im.shape[:2], np.float32)
    cv2.ellipse(m, ((x0 + x1) // 2, (y0 + y1) // 2), (w // 2, h // 2), 0, 0, 360, 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), max(w, h) / 8)[..., None]
    full = im.copy(); full[Y0:Y1, X0:X1] = b
    return (im * (1 - m) + full * m).astype(np.uint8)

def lamp(im):
    """Brightest warm blob = the lamp/candle; (x, y, r, mode) or None."""
    b, g, r = [im[..., i].astype(int) for i in range(3)]
    lum = (b + g + r) / 3
    m = ((lum > 200) & (r > b + 20)).astype(np.uint8)
    n, lab, st, cen = cv2.connectedComponentsWithStats(m)
    if n < 2: return None
    i = 1 + int(np.argmax(st[1:, 4])); a = st[i, 4]
    if a < 250: return None
    rad = int(np.clip(np.sqrt(a) * 1.6, 70, 220))
    return [int(cen[i][0]), int(cen[i][1]), rad, "flicker" if a > 3000 else "slow"]

OUTSIDE = {"b4_oil_rig_night", "d5_house_by_sea", "d9_bank_door_night", "e8_single_lamp", "f8b_house_moving_van", "g6_second_wave"}
lights = {}
for k, p in sorted(src.items()):
    im = cv2.imread(p)
    if k in DANIEL:
        name, box = DANIEL[k]
        h, w = im.shape[:2]
        if box is None:
            if name.endswith("_sq"):
                box = ((w - h) // 2, 0, (w + h) // 2, h)
            else:
                cw = h * 4 // 3; box = ((w - cw) // 2, 0, (w + cw) // 2, h)
        c = im[box[1]:box[3], box[0]:box[2]]
        side = 512 if name.endswith("_sq") else 960
        c = cv2.resize(c, (side, side if name.endswith("_sq") else side * 3 // 4), interpolation=cv2.INTER_AREA)
        cv2.imwrite(os.path.join(OUT, name + ".png"), c)
        continue
    new = srun.get(k, 0) >= NEW_RUN
    if new:
        if k in SCREENS6:
            tmp = "/tmp/_ep012_screen.png"
            screen(p, tmp, seed=sum(map(ord, k)), **SCREENS6[k]); im = cv2.imread(tmp)
        for bx in BLUR6.get(k, []):
            im = blur(im, bx)
    elif k in SCREENS:
        tmp = "/tmp/_ep012_screen.png"
        screen(p, tmp, seed=sum(map(ord, k)), **SCREENS[k]); im = cv2.imread(tmp)
    if not new and k in BLUR:
        for bx in (BLUR[k] if isinstance(BLUR[k], list) else [BLUR[k]]):
            im = blur(im, bx)
    cv2.imwrite(os.path.join(OUT, k + ".jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 92])
    dp = os.path.join(R, "depth", k + "_depth.png")
    if os.path.exists(dp):
        d = cv2.imread(dp, cv2.IMREAD_UNCHANGED).astype(np.float32)
        d = cv2.resize(d / d.max() * 255, (1024, 576), interpolation=cv2.INTER_AREA)
        d = cv2.GaussianBlur(d, (0, 0), 14)
        cv2.imwrite(os.path.join(OUT, k + "_depth.png"), np.clip(d, 0, 255).astype(np.uint8))
    else:
        print("NO DEPTH", k)
    if k not in OUTSIDE or k == "e8_single_lamp":
        L = lamp(im)
        if L: lights[k] = L
json.dump({} if srun.get("c2_grandma_baby", 0) >= NEW_RUN else {"c2_grandma_baby": "c2b_grandma_baby"},
          open("illustrations/ep012/subs.json", "w"))
json.dump(lights, open("illustrations/ep012/lights.json", "w"), indent=1)
print(len(src), "images,", len(lights), "lights")
