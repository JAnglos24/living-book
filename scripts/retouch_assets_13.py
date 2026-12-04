import json
import shutil
import subprocess
from pathlib import Path

CLI = r"D:\SymbiosArt\SymbiosPhotoStudio\photocraft-cli.exe"
PUB = Path(r"D:\Proyectos personales\personal branding\living_book_astro\public\assets")
SRC = Path(r"D:\Proyectos personales\personal branding\Living book\Chapter 13\assets")

FILES = [
    "chapter-13-drafting-table-review.jpg",
    "chapter-13-schedule-board.jpg",
    "chapter-13-refrigerator-parts-shelf.jpg",
    "chapter-13-travel-planning-desk.jpg",
    "chapter-13-transition-desk-blueprints-kanban.jpg",
    "chapter-13-checkout-counter-queue.jpg",
    "chapter-13-pharmacy-shelf-bottles.jpg",
    "chapter-13-modeling-compound-tin.jpg",
    "chapter-13-product-history-shelf.jpg",
    "chapter-13-roadmap-meeting-table.jpg",
]


def main() -> None:
    for name in FILES:
        in_path = PUB / name
        tmp_path = PUB / (name + ".tmp.jpg")
        cmd = [
            CLI,
            "run",
            str(in_path),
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
            str(tmp_path),
            "--format",
            "jpg",
            "--quality",
            "88",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0:
            raise RuntimeError(f"{name}: {res.stderr}\n{res.stdout}")
        shutil.move(str(tmp_path), str(in_path))
        shutil.copy2(str(in_path), str(SRC / name))
        print(f"Retouched {name} ({in_path.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()

