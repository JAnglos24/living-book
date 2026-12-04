import os
import subprocess
from PIL import Image, ImageOps

ARTIFACTS = r"C:\Users\jasos\.gemini\antigravity\brain\6b9c8145-b8e7-45c2-92eb-028f87872819"
ASSETS_OUT = r"D:\Proyectos personales\personal branding\living_book_astro\public\assets"
CHAP_ASSETS = r"D:\Proyectos personales\personal branding\Living book\Chapter 13\assets"
VECTORCRAFT = r"D:\SymbiosArt\SymbiosTrace\vectorcraft-cli.exe"

os.makedirs(ASSETS_OUT, exist_ok=True)
os.makedirs(CHAP_ASSETS, exist_ok=True)

PHOTOS = [
    ("chapter_13_drafting_table_review_1796347079218.jpg", "chapter-13-drafting-table-review.jpg", (3200, 1800)),
    ("chapter_13_schedule_board_1796347087831.jpg", "chapter-13-schedule-board.jpg", (1600, 2400)),
    ("chapter_13_refrigerator_parts_shelf_1796347083893.jpg", "chapter-13-refrigerator-parts-shelf.jpg", (1620, 2880)),
    ("chapter_13_travel_planning_desk_v2_1796347115897.jpg", "chapter-13-travel-planning-desk.jpg", (1600, 2400)),
    ("chapter_13_transition_desk_blueprints_kanban_v2_1796347121623.jpg", "chapter-13-transition-desk-blueprints-kanban.jpg", (3200, 1800)),
    ("chapter_13_checkout_counter_queue_1796347101964.jpg", "chapter-13-checkout-counter-queue.jpg", (1620, 2880)),
    ("chapter_13_pharmacy_shelf_bottles_1796347127200.jpg", "chapter-13-pharmacy-shelf-bottles.jpg", (1600, 2400)),
    ("chapter_13_modeling_compound_tin_1796347114405.jpg", "chapter-13-modeling-compound-tin.jpg", (2000, 2000)),
    ("chapter_13_product_history_shelf_1796347117481.jpg", "chapter-13-product-history-shelf.jpg", (1620, 2880)),
    ("chapter_13_roadmap_meeting_table_1796347125631.jpg", "chapter-13-roadmap-meeting-table.jpg", (1600, 2400)),
]

for src_name, dst_name, target_size in PHOTOS:
    src_path = os.path.join(ARTIFACTS, src_name)
    im = Image.open(src_path).convert("RGB")
    fitted = ImageOps.fit(im, target_size, method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    for folder in (ASSETS_OUT, CHAP_ASSETS):
        fitted.save(os.path.join(folder, dst_name), "JPEG", quality=86, progressive=True, optimize=True)
    print(f"OK {dst_name} -> {fitted.size}")

# Generate 13.11 technical line drawing (tower crane morphing into growing plant) -> 2000x2000 PNG RGBA
svg_13_11 = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="500" height="500">
  <!-- Base datum line (no numbers) -->
  <line x1="65" y1="425" x2="215" y2="425" stroke="#111418" stroke-width="2" stroke-linecap="round"/>
  <line x1="65" y1="418" x2="65" y2="432" stroke="#111418" stroke-width="1.5"/>
  <line x1="215" y1="418" x2="215" y2="432" stroke="#111418" stroke-width="1.5"/>
  <path d="M 215 425 C 265 425, 310 422, 355 415" fill="none" stroke="#0057D9" stroke-width="1.8" stroke-dasharray="4 4"/>
  <path d="M 355 415 C 385 410, 412 404, 435 398" fill="none" stroke="#111418" stroke-width="1.8" stroke-linecap="round"/>

  <!-- Left: Tower crane base & lattice mast -->
  <rect x="112" y="405" width="56" height="16" fill="none" stroke="#111418" stroke-width="2.5"/>
  <line x1="128" y1="405" x2="128" y2="155" stroke="#111418" stroke-width="2.6"/>
  <line x1="152" y1="405" x2="152" y2="155" stroke="#111418" stroke-width="2.6"/>
  <!-- Lattice cross bracing -->
  <path d="M128 380 L152 355 L128 330 L152 305 L128 280 L152 255 L128 230 L152 205 L128 180 L152 155" fill="none" stroke="#111418" stroke-width="1.8"/>
  <path d="M152 380 L128 355 L152 330 L128 305 L152 280 L128 255 L152 230 L128 205 L152 180 L128 155" fill="none" stroke="#111418" stroke-width="1.8"/>
  <!-- Operator cab & apex -->
  <rect x="152" y="160" width="18" height="22" fill="none" stroke="#111418" stroke-width="2"/>
  <polyline points="128,155 140,108 152,155" fill="none" stroke="#111418" stroke-width="2.5" stroke-linejoin="round"/>
  <!-- Counter-jib & counterweight -->
  <line x1="128" y1="155" x2="62" y2="155" stroke="#111418" stroke-width="2.5"/>
  <line x1="128" y1="170" x2="62" y2="170" stroke="#111418" stroke-width="2"/>
  <line x1="62" y1="155" x2="62" y2="170" stroke="#111418" stroke-width="2"/>
  <line x1="140" y1="108" x2="72" y2="155" stroke="#111418" stroke-width="1.6"/>
  <rect x="68" y="170" width="24" height="26" fill="none" stroke="#111418" stroke-width="2.2"/>
  <line x1="74" y1="178" x2="86" y2="178" stroke="#111418" stroke-width="1.5"/>
  <line x1="74" y1="186" x2="86" y2="186" stroke="#111418" stroke-width="1.5"/>

  <!-- Crane jib left segment (graphite) -->
  <line x1="152" y1="155" x2="232" y2="155" stroke="#111418" stroke-width="2.5"/>
  <line x1="152" y1="172" x2="232" y2="172" stroke="#111418" stroke-width="2"/>
  <path d="M152 172 L172 155 L192 172 L212 155 L232 172" fill="none" stroke="#111418" stroke-width="1.7"/>
  <line x1="140" y1="108" x2="232" y2="155" stroke="#111418" stroke-width="1.6"/>
  <!-- Trolley & hook line (suggested engineering lines) -->
  <rect x="195" y="172" width="14" height="7" fill="none" stroke="#111418" stroke-width="1.8"/>
  <line x1="202" y1="179" x2="202" y2="238" stroke="#111418" stroke-width="1.5" stroke-dasharray="3 3"/>
  <path d="M198 238 C198 247, 208 247, 208 240" fill="none" stroke="#111418" stroke-width="2" stroke-linecap="round"/>

  <!-- Suggested vertical dimension line (left, no numbers) -->
  <line x1="96" y1="155" x2="96" y2="405" stroke="#111418" stroke-width="1" stroke-dasharray="2 3"/>
  <line x1="90" y1="155" x2="102" y2="155" stroke="#111418" stroke-width="1"/>
  <line x1="90" y1="405" x2="102" y2="405" stroke="#111418" stroke-width="1"/>

  <!-- Center Transition Zone (Cobalt #0057D9): lattice dissolves into organic stem -->
  <path d="M 232 155 C 262 155, 282 170, 294 202 C 304 230, 304 268, 304 315 C 304 365, 316 396, 338 416"
        fill="none" stroke="#0057D9" stroke-width="2.8" stroke-linecap="round"/>
  <path d="M 232 172 C 254 172, 270 185, 279 212 C 288 238, 290 280, 290 330"
        fill="none" stroke="#0057D9" stroke-width="2" stroke-linecap="round"/>
  <path d="M 232 172 L 250 156 L 266 175 L 281 168"
        fill="none" stroke="#0057D9" stroke-width="1.6" stroke-linecap="round"/>
  <!-- Transition bud / geometric node -->
  <circle cx="288" cy="192" r="4" fill="none" stroke="#0057D9" stroke-width="2"/>
  <path d="M 294 218 C 312 204, 332 198, 348 202 C 336 218, 316 226, 294 218 Z"
        fill="none" stroke="#0057D9" stroke-width="2.2" stroke-linejoin="round"/>

  <!-- Right: Growing plant stem & branching leaves (Graphite #111418) -->
  <path d="M 338 416 C 344 378, 344 328, 340 278 C 336 232, 346 184, 366 142"
        fill="none" stroke="#111418" stroke-width="2.8" stroke-linecap="round"/>
  <!-- Root anchor curves -->
  <path d="M 338 416 C 325 426, 305 432, 285 432" fill="none" stroke="#111418" stroke-width="2" stroke-linecap="round"/>
  <path d="M 338 416 C 354 426, 376 430, 396 428" fill="none" stroke="#111418" stroke-width="2" stroke-linecap="round"/>

  <!-- Branch & Leaf 1 (right lower) -->
  <path d="M 342 325 C 368 308, 396 292, 424 276" fill="none" stroke="#111418" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 366 310 C 392 276, 424 264, 444 270 C 436 298, 404 316, 366 310 Z"
        fill="none" stroke="#111418" stroke-width="2.3" stroke-linejoin="round"/>
  <path d="M 366 310 C 394 295, 418 282, 438 273" fill="none" stroke="#111418" stroke-width="1.3"/>

  <!-- Branch & Leaf 2 (left mid) -->
  <path d="M 340 268 C 320 250, 298 242, 272 246" fill="none" stroke="#111418" stroke-width="2.1" stroke-linecap="round"/>
  <path d="M 334 264 C 310 236, 282 232, 264 244 C 276 266, 306 276, 334 264 Z"
        fill="none" stroke="#111418" stroke-width="2.2" stroke-linejoin="round"/>

  <!-- Branch & Leaf 3 (right upper) -->
  <path d="M 346 218 C 374 196, 404 182, 434 176" fill="none" stroke="#111418" stroke-width="2.2" stroke-linecap="round"/>
  <path d="M 358 208 C 384 174, 418 164, 440 174 C 430 202, 396 218, 358 208 Z"
        fill="none" stroke="#111418" stroke-width="2.3" stroke-linejoin="round"/>
  <path d="M 360 207 C 388 193, 412 183, 432 177" fill="none" stroke="#111418" stroke-width="1.3"/>

  <!-- Crown Leaf (top) -->
  <path d="M 366 142 C 362 110, 378 82, 402 74 C 412 102, 398 134, 366 142 Z"
        fill="none" stroke="#111418" stroke-width="2.4" stroke-linejoin="round"/>
  <path d="M 366 142 C 378 118, 390 96, 400 79" fill="none" stroke="#111418" stroke-width="1.3"/>
  <path d="M 354 166 C 334 138, 334 108, 352 92 C 368 112, 370 144, 354 166 Z"
        fill="none" stroke="#111418" stroke-width="2.1" stroke-linejoin="round"/>
</svg>
"""

svg_path = os.path.join(CHAP_ASSETS, "chapter-13-crane-plant-transparent.svg")
with open(svg_path, "w", encoding="utf-8") as f:
    f.write(svg_13_11)

for out_dir in (ASSETS_OUT, CHAP_ASSETS):
    png_out = os.path.join(out_dir, "chapter-13-crane-plant-transparent.png")
    res = subprocess.run([VECTORCRAFT, "convert", svg_path, png_out, "--scale", "4.0"], capture_output=True, text=True)
    print(f"VectorCraft 13.11 -> {png_out} rc={res.returncode} {res.stdout.strip()}")

