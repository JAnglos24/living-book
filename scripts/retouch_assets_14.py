import json
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageOps

CLI = r"D:\SymbiosArt\SymbiosPhotoStudio\photocraft-cli.exe"
RAW_DIR = Path(r"D:\Proyectos personales\personal branding\Living book\chapter 14\assets\raw")
CHAP_ASSETS = Path(r"D:\Proyectos personales\personal branding\Living book\chapter 14\assets")
PUB = Path(r"D:\Proyectos personales\personal branding\living_book_astro\public\assets")

CHAP_ASSETS.mkdir(parents=True, exist_ok=True)
PUB.mkdir(parents=True, exist_ok=True)

TARGETS = [
    ("chapter-14-warehouse-fulfillment-control-desk.png", "chapter-14-warehouse-fulfillment-control-desk.jpg", (3200, 1800)),
    ("chapter-14-catalog-card-drawer.png", "chapter-14-catalog-card-drawer.jpg", (1600, 2400)),
    ("chapter-14-modular-shelving-joints.png", "chapter-14-modular-shelving-joints.jpg", (1620, 2880)),
    ("chapter-14-overflowing-project-binders-desk.png", "chapter-14-overflowing-project-binders-desk.jpg", (1600, 2400)),
    ("chapter-14-year-end-budget-desk.png", "chapter-14-year-end-budget-desk.jpg", (3200, 1800)),
    ("chapter-14-cereal-ledger-scoop.png", "chapter-14-cereal-ledger-scoop.jpg", (2000, 2000)),
    ("chapter-14-hymnal-paper-bookmark.png", "chapter-14-hymnal-paper-bookmark.jpg", (3200, 1800)),
    ("chapter-14-portfolio-review-magnifier.png", "chapter-14-portfolio-review-magnifier.jpg", (1600, 2400)),
    ("chapter-14-classification-checklist-clipboard.png", "chapter-14-classification-checklist-clipboard.jpg", (1600, 2400)),
    ("chapter-14-world-map-shipping-routes.png", "chapter-14-world-map-shipping-routes.jpg", (3200, 1800)),
]


def main() -> None:
    for raw_name, dst_name, target_size in TARGETS:
        raw_path = RAW_DIR / raw_name
        if not raw_path.exists():
            raise FileNotFoundError(f"Missing raw FLUX image: {raw_path}")

        # 1. Fit to exact editorial aspect & resolution with Lanczos
        im = Image.open(raw_path).convert("RGB")
        fitted = ImageOps.fit(im, target_size, method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
        tmp_png = RAW_DIR / (dst_name + ".fitted.png")
        fitted.save(tmp_png, "PNG")

        # 2. Retouch in Symbios PhotoStudio (brightnessContrast, vibrance, unsharpMask) -> progressive JPEG
        out_pub = PUB / dst_name
        cmd = [
            CLI,
            "run",
            str(tmp_png),
            "--cmd",
            "image.adjustments.brightnessContrast",
            "--params",
            json.dumps({"brightness": 2, "contrast": 8}),
            "--cmd",
            "image.adjustments.vibrance",
            "--params",
            json.dumps({"vibrance": 10, "saturation": -2}),
            "--cmd",
            "filter.sharpen.unsharpMask",
            "--params",
            json.dumps({"amount": 28, "radius": 0.9, "threshold": 3}),
            "--out",
            str(out_pub),
            "--format",
            "jpg",
            "--quality",
            "88",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"{dst_name}: {res.stderr}\n{res.stdout}")
        tmp_png.unlink(missing_ok=True)
        shutil.copy2(str(out_pub), str(CHAP_ASSETS / dst_name))
        print(f"Retouched {dst_name} {target_size} ({out_pub.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
