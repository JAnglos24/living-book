import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, r"D:\symbios_global_core")
sys.path.insert(0, r"D:\symbios_global_core\swarm\engines\openclawd-sd-local\scripts")

from flux_gen import flux_render

CHAP_DIR = Path(r"D:\Proyectos personales\personal branding\Living book\Chapter15")
CHAP_ASSETS = CHAP_DIR / "assets"
RAW_DIR = CHAP_ASSETS / "raw"
ASSETS_OUT = Path(r"D:\Proyectos personales\personal branding\living_book_astro\public\assets")
VECTORCRAFT = r"D:\SymbiosArt\SymbiosTrace\vectorcraft-cli.exe"

CHAP_ASSETS.mkdir(parents=True, exist_ok=True)
RAW_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_OUT.mkdir(parents=True, exist_ok=True)

IMAGES = [
    (
        "15.1",
        "chapter-15-ecommerce-holiday-delivery-calendar.png",
        (1024, 576),
        151,
        "Editorial horizontal photograph of an e-commerce planning desk: a December wall calendar with a circled date in pencil (no real year visible), a printed card comparing two generic items side by side (no actual readable text), and a small unmarked shipping box in the background, out of focus. Cool year-end office lighting. No people. A minimal cobalt-blue accent on the date circle. Centered composition to survive 4:5 mobile crop. Ratio 16:9. No logos, brands, real meaning numbers, readable text, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.2",
        "chapter-15-strategy-pivot-pinboard.png",
        (640, 960),
        152,
        "Vertical elongated editorial photograph of an office cork pinboard with eight to ten index cards pinned, two or three crossed out with a pencil line, reorganized around a slightly larger central card (no actual readable text on any). Uniform daylight office lighting, no people. A minimal cobalt-blue accent on the edge of the central card. Vertical composition with the pinboard occupying most of the frame. Ratio 2:3. No logos, brands, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.3",
        "chapter-15-funnel-filter-marbles.png",
        (576, 1024),
        153,
        "Vertical elongated editorial photograph of an industrial wire mesh funnel, mounted on a laboratory stand, with multi-colored glass marbles falling from a wide tray at the top into a narrow tube at the bottom, some marbles still in transit. Neutral studio background, side light revealing the metal. A minimal cobalt-blue accent on a single marble. Centered vertical composition. Ratio 9:16. No logos, brands, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.5",
        "chapter-15-backlog-scale-cards.png",
        (1024, 576),
        155,
        "Editorial horizontal photograph of a classic two-pan scale (laboratory or kitchen balance), with three index cards stacked on one pan and a set of small metal weights on the other, in approximate balance. Neutral studio background, soft overhead light. No people. A minimal cobalt-blue accent on a card edge. Centered composition to survive 4:5 mobile crop. Ratio 16:9. No logos, brands, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.6",
        "chapter-15-thermos-leak-test.png",
        (640, 960),
        156,
        "Vertical elongated editorial photograph of an unbranded stainless steel thermos standing on a laboratory-style test bench, with a single water droplet visible near the lid and a neutral cloth rag beside it. Uniform cold laboratory lighting. No people. A minimal cobalt-blue accent on the lid ring. Centered vertical composition. Ratio 2:3. No logos, brands, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.7",
        "chapter-15-two-product-generations-shelf.png",
        (576, 1024),
        157,
        "Vertical elongated editorial photograph of two generations of a generic small home appliance (for example, two slightly different silhouette water kettles, unbranded), displayed side by side on a museum shelf lit with spot overhead light, dark neutral background behind. No people. A minimal cobalt-blue accent on the base of one of the two objects. Centered vertical composition. Ratio 9:16. No logos, brands, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.8",
        "chapter-15-committee-capacity-table.png",
        (1024, 576),
        158,
        "Editorial horizontal photograph of a small meeting table viewed from above at an angle, with index cards arranged in three clearly separated columns (no actual readable text), a coffee cup and a closed folder at the table edge. Daytime office lighting, no people. A minimal cobalt-blue accent on a single card. Centered composition to survive 4:5 mobile crop. Ratio 16:9. No logos, brands, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.9",
        "chapter-15-retail-dispatch-board-holiday.png",
        (1024, 576),
        159,
        "Editorial horizontal photograph of a retail distribution warehouse dispatch board, with delivery route cards held by magnets in rows (no actual readable text), an analog wall clock visible in the background and a portable radio on a metal table. Cold industrial lighting, no people. A minimal cobalt-blue accent on a single route card. Centered composition to survive 4:5 mobile crop. Ratio 16:9. No logos, brands, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.10",
        "chapter-15-stakeholder-corkboard-map.png",
        (640, 960),
        1510,
        "Vertical elongated editorial photograph of an office corkboard with six to eight small cards connected by colored thread (red, blue, neutral) between pushpins, forming a relationship map with no actual readable text. Uniform daytime office lighting, no people. A minimal cobalt-blue accent on one of the threads. Vertical composition with the corkboard occupying most of the frame. Ratio 2:3. No logos, brands, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.11",
        "chapter-15-three-tier-document-tray.png",
        (768, 768),
        1511,
        "Square macro photograph of a three-tier stackable office document tray, each level holding a slightly visible distinct neutral-colored folder (grey, paper, graphite), on a light wood desk. Side daytime office lighting. Centered and symmetrical composition. A minimal cobalt-blue accent on the top folder edge. Ratio 1:1. No logos, brands, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
    (
        "15.13",
        "chapter-15-paint-lab-color-swatches.png",
        (1024, 576),
        1513,
        "Editorial horizontal photograph of a paint laboratory workbench: eight to ten unbranded color sample rectangular cards, three small glass jars with paint of different tones, and a beaker with clear liquid, all arranged with technical discipline. Uniform cold laboratory lighting. No people. A minimal cobalt-blue accent on a single color sample. Centered composition to survive 4:5 mobile crop. Ratio 16:9. No logos, brands, real product names, readable text, real meaning numbers, watermarks, or identifiable faces; no 3D render look.",
    ),
]

SVG_15_12 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="500" height="500">
  <!-- Central change node connected to 4 systems -->
  <!-- Central node circle and emanating lines in Cobalt #0057D9 -->
  <circle cx="250" cy="250" r="18" fill="none" stroke="#0057D9" stroke-width="3.2"/>
  <circle cx="250" cy="250" r="6" fill="#0057D9"/>
  
  <!-- Branching paths to 4 secondary nodes -->
  <line x1="250" y1="232" x2="250" y2="110" stroke="#0057D9" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="268" y1="250" x2="390" y2="250" stroke="#0057D9" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="250" y1="268" x2="250" y2="390" stroke="#0057D9" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="232" y1="250" x2="110" y2="250" stroke="#0057D9" stroke-width="2.6" stroke-linecap="round"/>

  <!-- 4 Secondary System Nodes in Graphite #111418 -->
  <!-- Top: Checkout -->
  <rect x="210" y="70" width="80" height="40" rx="4" fill="none" stroke="#111418" stroke-width="2.0"/>
  <line x1="225" y1="90" x2="275" y2="90" stroke="#111418" stroke-width="1.2"/>

  <!-- Right: Billing -->
  <rect x="350" y="210" width="80" height="40" rx="4" fill="none" stroke="#111418" stroke-width="2.0"/>
  <line x1="365" y1="230" x2="415" y2="230" stroke="#111418" stroke-width="1.2"/>

  <!-- Bottom: Returns -->
  <rect x="210" y="390" width="80" height="40" rx="4" fill="none" stroke="#111418" stroke-width="2.0"/>
  <line x1="225" y1="410" x2="275" y2="410" stroke="#111418" stroke-width="1.2"/>

  <!-- Left: Reporting -->
  <rect x="70" y="210" width="80" height="40" rx="4" fill="none" stroke="#111418" stroke-width="2.0"/>
  <line x1="85" y1="230" x2="135" y2="230" stroke="#111418" stroke-width="1.2"/>
</svg>
"""

def main():
    svg_path = CHAP_ASSETS / "chapter-15-cascading-change-systems-transparent.svg"
    svg_path.write_text(SVG_15_12, encoding="utf-8")
    for out_dir in (ASSETS_OUT, CHAP_ASSETS):
        png_out = out_dir / "chapter-15-cascading-change-systems-transparent.png"
        res = subprocess.run([VECTORCRAFT, "convert", str(svg_path), str(png_out), "--scale", "4.0"], capture_output=True, text=True)
        print(f"VectorCraft 15.12 -> {png_out} rc={res.returncode} {res.stdout.strip()}")

    for fig, fname, (w, h), seed, prompt in IMAGES:
        out_path = RAW_DIR / fname
        if out_path.exists():
            print(f"SKIP {fig} (already exists): {out_path}")
            continue
        t0 = time.time()
        print(f"Generating {fig} ({w}x{h}) -> {fname} ...", flush=True)
        flux_render(prompt, out_path, width=w, height=h, seed=seed, steps=4)
        print(f"DONE {fig} in {time.time() - t0:.1f}s -> {out_path}", flush=True)

if __name__ == "__main__":
    main()