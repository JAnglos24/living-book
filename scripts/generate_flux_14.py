import json
import os
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, r"D:\symbios_global_core")
sys.path.insert(0, r"D:\symbios_global_core\swarm\engines\openclawd-sd-local\scripts")

from flux_gen import flux_render

CHAP_DIR = Path(r"D:\Proyectos personales\personal branding\Living book\chapter 14")
CHAP_ASSETS = CHAP_DIR / "assets"
RAW_DIR = CHAP_ASSETS / "raw"
ASSETS_OUT = Path(r"D:\Proyectos personales\personal branding\living_book_astro\public\assets")
VECTORCRAFT = r"D:\SymbiosArt\SymbiosTrace\vectorcraft-cli.exe"

CHAP_ASSETS.mkdir(parents=True, exist_ok=True)
RAW_DIR.mkdir(parents=True, exist_ok=True)
ASSETS_OUT.mkdir(parents=True, exist_ok=True)

# Base FLUX dimensions (divisible by 16, matching aspect ratios; upscaled & retouched in PhotoStudio)
IMAGES = [
    (
        "14.1",
        "chapter-14-warehouse-fulfillment-control-desk.png",
        (1024, 576),
        101,
        "Editorial still-life photograph of a warehouse fulfillment control desk: stacked blank printed order tickets with lines and checkboxes (no readable text), a two-way handheld radio, a powered-off computer monitor with a dark screen reflecting warehouse light, and an out-of-focus empty conveyor belt under cool industrial lighting in the background. Pale off-white paper and graphite tones, a single minimal cobalt-blue #0057D9 accent on the radio edge or binder clip. Centered composition for 4:5 mobile crop. No people, no text, no logos, no watermarks, no 3D render look.",
    ),
    (
        "14.2",
        "chapter-14-catalog-card-drawer.png",
        (640, 960),
        102,
        "Vertical editorial photograph of a wooden library catalog card drawer, partially open, filled with blank white index cards separated by category dividers with abstract markings (no readable text), lit by the warm beam of an out-of-frame articulated desk lamp. Aged wood and paper textures, graphite and soft grey tones, a single minimal cobalt-blue #0057D9 accent on one divider tab. Drawer in the lower third with generous empty space above. No people, no text, no logos, no watermarks, no 3D render look.",
    ),
    (
        "14.3",
        "chapter-14-modular-shelving-joints.png",
        (576, 1024),
        103,
        "Tall vertical editorial photograph of a generic light-wood modular shelving system with vertical uprights and shelves of varying depths joined by visible metal connectors, forming a coherent structure of independent modules. Soft natural side light revealing the joints and connections. Completely empty shelves with no decorative objects. Graphite and soft grey tones, a single minimal cobalt-blue #0057D9 accent on one metal connector. Centered vertical composition. No people, no text, no logos, no brands, no watermarks, no 3D render look.",
    ),
    (
        "14.4",
        "chapter-14-overflowing-project-binders-desk.png",
        (640, 960),
        104,
        "Vertical editorial photograph of an office desk from a slightly elevated angle: five or six plain unbranded cardboard project binders stacked irregularly, several half-open revealing loose blank sheets inside, with neutral-colored side tabs sticking out (no readable text). Daylight office lighting, graphite and soft grey tones, a single minimal cobalt-blue #0057D9 accent on one binder tab. Stack centered with generous negative space around. No people, no text, no logos, no watermarks, no 3D render look.",
    ),
    (
        "14.5",
        "chapter-14-year-end-budget-desk.png",
        (1024, 576),
        105,
        "Horizontal editorial photograph of a year-end financial planning desk: a classic desktop calculator, an open wall calendar showing two adjacent monthly grids (no visible year numbers or readable text), an open accounting ledger with hand-drawn columns (no legible figures), and a pen resting on top. Cool late-afternoon office light, graphite and soft grey tones, a single minimal cobalt-blue #0057D9 accent on the calendar clip or calculator edge. Centered composition for 4:5 mobile crop. No people, no text, no logos, no watermarks, no 3D render look.",
    ),
    (
        "14.6",
        "chapter-14-cereal-ledger-scoop.png",
        (768, 768),
        106,
        "Square macro editorial photograph of an unlabelled clear glass jar filled with plain unglazed corn flakes, beside a rustic wooden scoop and a half-open antique hardcover ledger with hand-drawn columns (no legible numbers), resting on a dark wooden table. Warm side light highlighting the flake texture, centered symmetrical composition, a single minimal cobalt-blue #0057D9 accent on a book page edge. No people, no logos, no brand names, no readable text, no watermarks, no 3D render look.",
    ),
    (
        "14.7",
        "chapter-14-hymnal-paper-bookmark.png",
        (1024, 576),
        107,
        "Horizontal editorial photograph of an unbranded hardcover hymnal book (no title or crest) lying open on a wooden table, with a small square piece of light paper visibly peeling away from one of the inner pages, about to fall. Soft natural window side light, graphite and soft grey tones, a single minimal cobalt-blue #0057D9 accent on the edge of the paper bookmark. Centered composition for 4:5 mobile crop. No people, no readable text, no logos, no watermarks, no 3D render look.",
    ),
    (
        "14.8",
        "chapter-14-portfolio-review-magnifier.png",
        (640, 960),
        108,
        "Top-down vertical editorial photograph of a metal-handled magnifying glass resting on a printed sheet showing several generic horizontal timeline bars overlapping across multiple spans (no readable text or dates), on a wooden office desk. Even daylight, graphite and soft grey tones, a single minimal cobalt-blue #0057D9 accent on one timeline bar under the magnifier. Vertical composition with the sheet filling most of the frame. No people, no text, no logos, no watermarks, no 3D render look.",
    ),
    (
        "14.9",
        "chapter-14-classification-checklist-clipboard.png",
        (640, 960),
        109,
        "Vertical editorial photograph of a wooden clipboard holding a printed sheet divided into four generic columns with abstract header bars (no readable text) and several cells marked with hand-drawn pencil checkmarks, resting on a wooden table beside a pencil. Daylight office lighting, graphite and soft grey tones, a single minimal cobalt-blue #0057D9 accent on one checkmark. Centered vertical composition. No people, no text, no logos, no watermarks, no 3D render look.",
    ),
    (
        "14.10",
        "chapter-14-world-map-shipping-routes.png",
        (1024, 576),
        110,
        "Horizontal editorial photograph of a paper world map spread out on a logistics desk, with two or three shipping routes marked by hand with thread or pencil between generic ports (no legible country names), and a wooden-handled customs stamp resting on a corner of the map. Daylight office lighting, graphite and soft grey tones, a single minimal cobalt-blue #0057D9 accent on one route thread. Centered composition for 4:5 mobile crop. No people, no readable text, no logos, no watermarks, no 3D render look.",
    ),
]

SVG_14_11 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="500" height="500">
  <!-- Suggested industrial datum & tick marks (no numbers) -->
  <line x1="65" y1="365" x2="435" y2="365" stroke="#111418" stroke-width="1.2" stroke-dasharray="3 4"/>
  <line x1="65" y1="358" x2="65" y2="372" stroke="#111418" stroke-width="1.4"/>
  <line x1="165" y1="358" x2="165" y2="372" stroke="#0057D9" stroke-width="1.6"/>
  <line x1="335" y1="358" x2="335" y2="372" stroke="#0057D9" stroke-width="1.6"/>
  <line x1="435" y1="358" x2="435" y2="372" stroke="#111418" stroke-width="1.4"/>

  <!-- Left: Single incoming conveyor / production rail -->
  <line x1="65" y1="242" x2="148" y2="242" stroke="#111418" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="65" y1="258" x2="148" y2="258" stroke="#111418" stroke-width="2.6" stroke-linecap="round"/>
  <!-- Rail sleepers / rollers -->
  <line x1="80" y1="238" x2="80" y2="262" stroke="#111418" stroke-width="1.6"/>
  <line x1="102" y1="238" x2="102" y2="262" stroke="#111418" stroke-width="1.6"/>
  <line x1="124" y1="238" x2="124" y2="262" stroke="#111418" stroke-width="1.6"/>

  <!-- Split junction (Cobalt #0057D9) -->
  <circle cx="165" cy="250" r="6" fill="none" stroke="#0057D9" stroke-width="2.4"/>
  <path d="M 148 242 C 156 242, 160 245, 165 250" fill="none" stroke="#0057D9" stroke-width="2.2"/>
  <path d="M 148 258 C 156 258, 160 255, 165 250" fill="none" stroke="#0057D9" stroke-width="2.2"/>
  <path d="M 165 250 C 185 250, 190 150, 215 150" fill="none" stroke="#0057D9" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 165 250 C 185 250, 192 215, 215 215" fill="none" stroke="#0057D9" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 165 250 C 185 250, 192 285, 215 285" fill="none" stroke="#0057D9" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 165 250 C 185 250, 190 340, 215 340" fill="none" stroke="#0057D9" stroke-width="2.2" stroke-linecap="round"/>

  <!-- Center: Four parallel project tracks (thinner graphite lines) -->
  <!-- Track 1 -->
  <line x1="215" y1="150" x2="285" y2="150" stroke="#111418" stroke-width="1.8"/>
  <rect x="236" y="143" width="28" height="14" fill="none" stroke="#111418" stroke-width="1.4"/>
  <!-- Track 2 -->
  <line x1="215" y1="215" x2="285" y2="215" stroke="#111418" stroke-width="1.8"/>
  <line x1="230" y1="210" x2="230" y2="220" stroke="#111418" stroke-width="1.4"/>
  <line x1="250" y1="210" x2="250" y2="220" stroke="#111418" stroke-width="1.4"/>
  <line x1="270" y1="210" x2="270" y2="220" stroke="#111418" stroke-width="1.4"/>
  <!-- Track 3 -->
  <line x1="215" y1="285" x2="285" y2="285" stroke="#111418" stroke-width="1.8" stroke-dasharray="6 3"/>
  <circle cx="250" cy="285" r="5" fill="none" stroke="#111418" stroke-width="1.4"/>
  <!-- Track 4 -->
  <line x1="215" y1="340" x2="285" y2="340" stroke="#111418" stroke-width="1.8"/>
  <path d="M 232 335 L 242 345 M 242 335 L 232 345 M 258 335 L 268 345 M 268 335 L 258 345" stroke="#111418" stroke-width="1.3"/>

  <!-- Merge junction (Cobalt #0057D9) -->
  <path d="M 285 150 C 310 150, 315 250, 335 250" fill="none" stroke="#0057D9" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 285 215 C 308 215, 315 250, 335 250" fill="none" stroke="#0057D9" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 285 285 C 308 285, 315 250, 335 250" fill="none" stroke="#0057D9" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 285 340 C 310 340, 315 250, 335 250" fill="none" stroke="#0057D9" stroke-width="2.2" stroke-linecap="round"/>
  <circle cx="335" cy="250" r="6" fill="none" stroke="#0057D9" stroke-width="2.4"/>
  <path d="M 335 250 C 340 244, 344 240, 352 240" fill="none" stroke="#0057D9" stroke-width="2.4"/>
  <path d="M 335 250 C 340 256, 344 260, 352 260" fill="none" stroke="#0057D9" stroke-width="2.4"/>

  <!-- Right: Single thicker continuous product line -->
  <line x1="352" y1="240" x2="435" y2="240" stroke="#111418" stroke-width="3.4" stroke-linecap="round"/>
  <line x1="352" y1="260" x2="435" y2="260" stroke="#111418" stroke-width="3.4" stroke-linecap="round"/>
  <line x1="370" y1="235" x2="370" y2="265" stroke="#111418" stroke-width="1.8"/>
  <line x1="392" y1="235" x2="392" y2="265" stroke="#111418" stroke-width="1.8"/>
  <line x1="414" y1="235" x2="414" y2="265" stroke="#111418" stroke-width="1.8"/>
  <!-- Continuation arrow head -->
  <polyline points="427,232 439,250 427,268" fill="none" stroke="#111418" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round"/>

  <!-- Vertical suggested dimension bracket on left (no numbers) -->
  <line x1="50" y1="150" x2="50" y2="340" stroke="#111418" stroke-width="1" stroke-dasharray="2 3"/>
  <line x1="44" y1="150" x2="56" y2="150" stroke="#111418" stroke-width="1"/>
  <line x1="44" y1="340" x2="56" y2="340" stroke="#111418" stroke-width="1"/>
</svg>
"""


def main():
    # 1. Generate 14.11 SVG -> 2000x2000 PNG RGBA via VectorCraft
    svg_path = CHAP_ASSETS / "chapter-14-assembly-line-branching-transparent.svg"
    svg_path.write_text(SVG_14_11, encoding="utf-8")
    for out_dir in (ASSETS_OUT, CHAP_ASSETS):
        png_out = out_dir / "chapter-14-assembly-line-branching-transparent.png"
        res = subprocess.run([VECTORCRAFT, "convert", str(svg_path), str(png_out), "--scale", "4.0"], capture_output=True, text=True)
        print(f"VectorCraft 14.11 -> {png_out} rc={res.returncode} {res.stdout.strip()}")

    # 2. Generate 10 FLUX images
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
