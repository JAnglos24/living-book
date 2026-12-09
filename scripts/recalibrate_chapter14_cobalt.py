import json
import shutil
import subprocess
from pathlib import Path
import cv2
import numpy as np

CLI = r"D:\SymbiosArt\SymbiosPhotoStudio\photocraft-cli.exe"
PUB = Path(r"D:\Proyectos personales\personal branding\living_book_astro\public\assets")
CHAP_ASSETS = Path(r"D:\Proyectos personales\personal branding\Living book\chapter 14\assets")


def get_cobalt_lut():
    """5-Stop Cobalt LUT matching #0057D9 (Braun/Rams Cobalt Blue)."""
    stops_l = np.array([0.00, 0.30, 0.60, 0.85, 1.00])
    stops_bgr = np.array([
        [70.0,  20.0,   0.0],   # L=0.00: #001446
        [140.0, 50.0,   0.0],   # L=0.30: #00328C
        [217.0, 87.0,   0.0],   # L=0.60: #0057D9
        [245.0, 160.0, 70.0],   # L=0.85: #46A0F5
        [255.0, 248.0, 238.0],  # L=1.00: #EEF8FF
    ])
    lut = np.zeros((256, 3), dtype=np.float32)
    for i in range(256):
        l = i / 255.0
        idx = np.searchsorted(stops_l, l)
        if idx == 0:
            lut[i] = stops_bgr[0]
        elif idx >= len(stops_l):
            lut[i] = stops_bgr[-1]
        else:
            t = (l - stops_l[idx - 1]) / (stops_l[idx] - stops_l[idx - 1])
            lut[i] = (1 - t) * stops_bgr[idx - 1] + t * stops_bgr[idx]
    return lut


COBALT_LUT = get_cobalt_lut()


def apply_cobalt_mask(img_bgr: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """Apply 5-Stop Cobalt LUT preserving local luminance & texture."""
    l_idx = np.clip(np.max(img_bgr, axis=-1), 0, 255).astype(np.uint8)
    cobalt_bgr = COBALT_LUT[l_idx]
    m = mask[..., None]
    out = img_bgr.astype(np.float32) * (1.0 - m) + cobalt_bgr * m
    return np.clip(out, 0, 255).astype(np.uint8)


def calibrate_existing_blue(img_bgr: np.ndarray, sat_min: float = 55.0) -> np.ndarray:
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV).astype(np.float32)
    h, s, v = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    hd = np.minimum(np.abs(h - 108.0), 180.0 - np.abs(h - 108.0))
    hue_w = np.clip(1.0 - hd / 26.0, 0.0, 1.0)
    sat_w = np.clip((s - sat_min) / 40.0, 0.0, 1.0)
    val_w = np.clip((v - 20.0) / 30.0, 0.0, 1.0)
    mask = hue_w * sat_w * val_w
    return apply_cobalt_mask(img_bgr, mask)


def add_cobalt_14_1_radio_band(img_bgr: np.ndarray) -> np.ndarray:
    """14.1: Add a clean #0057D9 cobalt accent band on the handheld radio's upper bezel/side."""
    H, W = img_bgr.shape[:2]
    # Radio sits on the right (~x: 73%-85%, y: 58%-93%). Place a subtle cobalt trim strip on the upper bezel (y: 59%-63%, x: 74.5%-84.5%)
    # and only tint pixels that are part of the dark radio housing (avoid bright background).
    mask = np.zeros((H, W), dtype=np.float32)
    y1, y2 = int(H * 0.595), int(H * 0.628)
    x1, x2 = int(W * 0.742), int(W * 0.848)
    roi = img_bgr[y1:y2, x1:x2]
    gray = cv2.cvtColor(roi, cv2.COLOR_BGR2GRAY)
    dark_body = (gray < 110).astype(np.float32)
    dark_body = cv2.GaussianBlur(dark_body, (5, 5), 0)
    mask[y1:y2, x1:x2] = dark_body
    # Boost luminance slightly inside the dark radio band so #0057D9 reads crisply
    boosted = img_bgr.copy().astype(np.float32)
    boosted[y1:y2, x1:x2] = np.clip(boosted[y1:y2, x1:x2] * 2.2 + 55.0, 0, 220)
    return apply_cobalt_mask(boosted.astype(np.uint8), mask * 0.92)


def add_cobalt_14_2_divider_tab(img_bgr: np.ndarray) -> np.ndarray:
    """14.2: Tint one single prominent index-card divider tab in #0057D9."""
    H, W = img_bgr.shape[:2]
    # Front-left card stack top edge (~y: 66%-69%, x: 38%-52%)
    mask = np.zeros((H, W), dtype=np.float32)
    pts = np.array([
        [int(W * 0.365), int(H * 0.680)],
        [int(W * 0.525), int(H * 0.642)],
        [int(W * 0.532), int(H * 0.656)],
        [int(W * 0.372), int(H * 0.695)],
    ], dtype=np.int32)
    cv2.fillPoly(mask, [pts], 1.0)
    mask = cv2.GaussianBlur(mask, (5, 5), 0)
    return apply_cobalt_mask(img_bgr, mask * 0.90)


def add_cobalt_14_3_connector(img_bgr: np.ndarray) -> np.ndarray:
    """14.3: Tint one central silver metal shelving connector in #0057D9."""
    H, W = img_bgr.shape[:2]
    # Silver metal connector sits right at the shelf-upright corner around x=47.3%, y=49.3%
    mask = np.zeros((H, W), dtype=np.float32)
    cx, cy = int(W * 0.473), int(H * 0.493)
    rx, ry = int(W * 0.014), int(H * 0.009)
    cv2.ellipse(mask, (cx, cy), (rx, ry), 0, 0, 360, 1.0, -1)
    mask = cv2.GaussianBlur(mask, (5, 5), 0)
    return apply_cobalt_mask(img_bgr, mask * 0.95)


def add_cobalt_14_4_binder_tab(img_bgr: np.ndarray) -> np.ndarray:
    """14.4: Add a clean #0057D9 cobalt index tab tucked into the 3rd binder's pages."""
    H, W = img_bgr.shape[:2]
    mask = np.zeros((H, W), dtype=np.float32)
    pts = np.array([
        [int(W * 0.805), int(H * 0.498)],
        [int(W * 0.848), int(H * 0.496)],
        [int(W * 0.852), int(H * 0.518)],
        [int(W * 0.808), int(H * 0.520)],
    ], dtype=np.int32)
    cv2.fillPoly(mask, [pts], 1.0)
    mask = cv2.GaussianBlur(mask, (5, 5), 0)
    out = img_bgr.copy()
    cv2.fillPoly(out, [pts], (210, 210, 210))
    return apply_cobalt_mask(out, mask * 0.92)


def add_cobalt_14_6_book_ribbon(img_bgr: np.ndarray) -> np.ndarray:
    """14.6: Calibrate existing blue spine/edge and add a crisp #0057D9 bookmark ribbon on the ledger."""
    out = calibrate_existing_blue(img_bgr, sat_min=35.0)
    H, W = out.shape[:2]
    # Small cobalt bookmark ribbon emerging from bottom-right of the open ledger (~x: 88%-91%, y: 74%-84%)
    mask = np.zeros((H, W), dtype=np.float32)
    pts = np.array([
        [int(W * 0.880), int(H * 0.720)],
        [int(W * 0.915), int(H * 0.735)],
        [int(W * 0.945), int(H * 0.810)],
        [int(W * 0.910), int(H * 0.815)],
    ], dtype=np.int32)
    cv2.fillPoly(mask, [pts], 1.0)
    mask = cv2.GaussianBlur(mask, (5, 5), 0)
    return apply_cobalt_mask(out, mask * 0.92)


def main():
    custom = {
        "chapter-14-warehouse-fulfillment-control-desk.jpg": add_cobalt_14_1_radio_band,
        "chapter-14-catalog-card-drawer.jpg": add_cobalt_14_2_divider_tab,
        "chapter-14-modular-shelving-joints.jpg": add_cobalt_14_3_connector,
        "chapter-14-overflowing-project-binders-desk.jpg": add_cobalt_14_4_binder_tab,
        "chapter-14-cereal-ledger-scoop.jpg": add_cobalt_14_6_book_ribbon,
    }

    for p in sorted(PUB.glob("chapter-14-*.jpg")):
        img = cv2.imread(str(p))
        if p.name in custom:
            res_img = custom[p.name](img)
        else:
            res_img = calibrate_existing_blue(img, sat_min=55.0)

        tmp_png = PUB / (p.name + ".cobalt.png")
        cv2.imwrite(str(tmp_png), res_img)

        # Finalize through Symbios PhotoStudio CLI for clean progressive JPEG output
        cmd = [
            CLI, "run", str(tmp_png),
            "--cmd", "filter.sharpen.unsharpMask",
            "--params", json.dumps({"amount": 12, "radius": 0.6, "threshold": 2}),
            "--out", str(p),
            "--format", "jpg",
            "--quality", "88",
        ]
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(f"{p.name}: {r.stderr}")
        tmp_png.unlink(missing_ok=True)
        shutil.copy2(str(p), str(CHAP_ASSETS / p.name))
        print(f"Cobalt calibrated: {p.name} ({p.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
