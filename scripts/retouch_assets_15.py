import json
import shutil
import subprocess
from pathlib import Path
from PIL import Image, ImageOps

CLI = r"D:\SymbiosArt\SymbiosPhotoStudio\photocraft-cli.exe"
RAW_DIR = Path(r"D:\Proyectos personales\personal branding\Living book\Chapter15\assets\raw")
CHAP_ASSETS = Path(r"D:\Proyectos personales\personal branding\Living book\Chapter15\assets")
PUB = Path(r"D:\Proyectos personales\personal branding\living_book_astro\public\assets")

CHAP_ASSETS.mkdir(parents=True, exist_ok=True)
PUB.mkdir(parents=True, exist_ok=True)

TARGETS = [
    # 5 posters 16:9 -> (3200, 1800)
    ("chapter-15-ecommerce-holiday-delivery-calendar.png", "chapter-15-ecommerce-holiday-delivery-calendar.jpg", (3200, 1800)),
    ("chapter-15-backlog-scale-cards.png", "chapter-15-backlog-scale-cards.jpg", (3200, 1800)),
    ("chapter-15-committee-capacity-table.png", "chapter-15-committee-capacity-table.jpg", (3200, 1800)),
    ("chapter-15-retail-dispatch-board-holiday.png", "chapter-15-retail-dispatch-board-holiday.jpg", (3200, 1800)),
    ("chapter-15-paint-lab-color-swatches.png", "chapter-15-paint-lab-color-swatches.jpg", (3200, 1800)),
    # 3 fotos 2:3 -> (1600, 2400)
    ("chapter-15-strategy-pivot-pinboard.png", "chapter-15-strategy-pivot-pinboard.jpg", (1600, 2400)),
    ("chapter-15-thermos-leak-test.png", "chapter-15-thermos-leak-test.jpg", (1600, 2400)),
    ("chapter-15-stakeholder-corkboard-map.png", "chapter-15-stakeholder-corkboard-map.jpg", (1600, 2400)),
    # 2 fotos 9:16 -> (1620, 2880)
    ("chapter-15-funnel-filter-marbles.png", "chapter-15-funnel-filter-marbles.jpg", (1620, 2880)),
    ("chapter-15-two-product-generations-shelf.png", "chapter-15-two-product-generations-shelf.jpg", (1620, 2880)),
    # 1 foto 1:1 -> (2000, 2000)
    ("chapter-15-three-tier-document-tray.png", "chapter-15-three-tier-document-tray.jpg", (2000, 2000)),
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
            "86",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"{dst_name}: {res.stderr}\n{res.stdout}")
        tmp_png.unlink(missing_ok=True)
        shutil.copy2(str(out_pub), str(CHAP_ASSETS / dst_name))
        print(f"Retouched {dst_name} {target_size} ({out_pub.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()