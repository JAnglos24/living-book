import os

B = r"D:\Proyectos personales\personal branding\living_book_astro"
S12 = "12-shipping-without-losing-the-argument"
S11 = "11-ux-as-a-structural-discipline"

DEK_EN = "The launch is an operational event; the evidence that follows decides whether the product can keep its promise."
DEK_ES = "El lanzamiento es un evento operativo; la evidencia que sigue decide si el producto puede cumplir su promesa."

def edit(path, pairs):
    with open(path, "r", encoding="utf-8") as f:
        s = f.read()
    for old, new in pairs:
        assert s.count(old) == 1, f"Pattern count != 1 ({s.count(old)}) in {path}:\n{old[:120]}"
        s = s.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print("ok", path)

# 1. Unlock Chapter 11 -> 12
edit(os.path.join(B, "src", "content", "ebook", f"{S11}.mdx"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Next chapter &rarr;</div><div class="ctitle">12 — in development</div></div>',
     f'<a class="next" href="/ebook/{S12}/"><div class="dir">Next chapter &rarr;</div><div class="ctitle">12 — Shipping Without Losing the Argument</div></a>')
])

edit(os.path.join(B, "src", "pages", "es", "ebook", S11, "index.astro"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">12 — en desarrollo</div></div>',
     f'<a class="next" href="/es/ebook/{S12}/"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">12 — Lanzar sin perder el argumento</div></a>')
])

# 2. EN Index
card_11_en = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-11-studio-prototype-hands.jpg" alt="Chapter 11 hero">
      <span class="ch-num" aria-hidden="true">11</span>
      <div class="body">
        <p class="kicker">Part III &middot; Building Digital Products &mdash; Chapter 11</p>
        <h3><a href="/ebook/{S11}/">UX as a Structural Discipline</a></h3>
        <p class="dek">Experience begins before the interface and keeps changing after delivery: from industrial prototypes to digital services.</p>
        <a class="link" href="/ebook/{S11}/">Read chapter 11 &rarr;</a>
      </div>
    </article>'''

card_12_en = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-12-production-line-molds.jpg" alt="Chapter 12 hero">
      <span class="ch-num" aria-hidden="true">12</span>
      <div class="body">
        <p class="kicker">Part III &middot; Building Digital Products &mdash; Chapter 12</p>
        <h3><a href="/ebook/{S12}/">Shipping Without Losing the Argument</a></h3>
        <p class="dek">{DEK_EN}</p>
        <a class="link" href="/ebook/{S12}/">Read chapter 12 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.11</span>', '<span class="num" aria-hidden="true">0.12</span>'),
    ('Living edition 0.11 — 11 of ~20 chapters published — updated weekly', 'Living edition 0.12 — 12 of ~20 chapters published — updated weekly'),
    ('<div><b>11</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>', '<div><b>12</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>'),
    (f'<a href="/ebook/{S11}/">Chapter 11 of 20 (planned) &rarr;</a>', f'<a href="/ebook/{S12}/">Chapter 12 of 20 (planned) &rarr;</a>'),
    (card_11_en, card_12_en),
    ('<div class="partmeta"><b>Part III — Building Digital Products</b><span>3 of 4 published</span></div>',
     '<div class="partmeta"><b>Part III — Building Digital Products</b><span>4 of 4 published</span></div>'),
    ('<li><span class="n">12</span><span class="t locked">Shipping Without Losing the Argument</span><span class="st">Upcoming</span></li>',
     f'<li class="published"><a href="/ebook/{S12}/"><span class="n">12</span><span class="t">Shipping Without Losing the Argument</span><span class="st">Published</span></a></li>'),
    ('<li><b>Edition 0.11</b> Chapter 11 published — 17 Nov 2026</li>',
     '<li><b>Edition 0.12</b> Chapter 12 published — 26 Nov 2026</li>\n        <li><b>Edition 0.11</b> Chapter 11 published — 17 Nov 2026</li>'),
    ('Download PDF &mdash; Edition 0.11', 'Download PDF &mdash; Edition 0.12'),
    ('<li><a href="#toc"><span class="n">III</span><span class="t">Building Digital Products</span><span class="st">3/4</span></a></li>',
     '<li><a href="#toc"><span class="n">III</span><span class="t">Building Digital Products</span><span class="st">4/4</span></a></li>'),
])

# 3. ES Index
card_11_es = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-11-studio-prototype-hands.jpg" alt="Capítulo 11 hero">
      <span class="ch-num" aria-hidden="true">11</span>
      <div class="body">
        <p class="kicker">Parte III &middot; Construir Productos Digitales &mdash; Capítulo 11</p>
        <h3><a href="/es/ebook/{S11}/">El UX como disciplina estructural</a></h3>
        <p class="dek">La experiencia empieza antes de la interfaz y sigue cambiando después de la entrega: de los prototipos industriales a los servicios digitales.</p>
        <a class="link" href="/es/ebook/{S11}/">Leer el capítulo 11 &rarr;</a>
      </div>
    </article>'''

card_12_es = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-12-production-line-molds.jpg" alt="Capítulo 12 hero">
      <span class="ch-num" aria-hidden="true">12</span>
      <div class="body">
        <p class="kicker">Parte III &middot; Construir Productos Digitales &mdash; Capítulo 12</p>
        <h3><a href="/es/ebook/{S12}/">Lanzar sin perder el argumento</a></h3>
        <p class="dek">{DEK_ES}</p>
        <a class="link" href="/es/ebook/{S12}/">Leer el capítulo 12 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "es", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.11</span>', '<span class="num" aria-hidden="true">0.12</span>'),
    ('Edición viva 0.11 — 11 de ~20 capítulos publicados — se actualiza cada semana', 'Edición viva 0.12 — 12 de ~20 capítulos publicados — se actualiza cada semana'),
    ('<div><b>11</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>', '<div><b>12</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>'),
    (f'<a href="/es/ebook/{S11}/">Capítulo 11 de 20 (planeados) &rarr;</a>', f'<a href="/es/ebook/{S12}/">Capítulo 12 de 20 (planeados) &rarr;</a>'),
    (card_11_es, card_12_es),
    ('<div class="partmeta"><b>Parte III — Construir Productos Digitales</b><span>3 de 4 publicados</span></div>',
     '<div class="partmeta"><b>Parte III — Construir Productos Digitales</b><span>4 de 4 publicados</span></div>'),
    ('<li><span class="n">12</span><span class="t locked">Lanzar sin perder el argumento</span><span class="st">Próximamente</span></li>',
     f'<li class="published"><a href="/es/ebook/{S12}/"><span class="n">12</span><span class="t">Lanzar sin perder el argumento</span><span class="st">Publicado</span></a></li>'),
    ('<li><b>Edición 0.11</b> Capítulo 11 publicado — 17 nov 2026</li>',
     '<li><b>Edición 0.12</b> Capítulo 12 publicado — 26 nov 2026</li>\n        <li><b>Edición 0.11</b> Capítulo 11 publicado — 17 nov 2026</li>'),
    ('Descargar PDF &mdash; Edición 0.11', 'Descargar PDF &mdash; Edición 0.12'),
    ('<li><a href="#toc"><span class="n">III</span><span class="t">Construir Productos Digitales</span><span class="st">3/4</span></a></li>',
     '<li><a href="#toc"><span class="n">III</span><span class="t">Construir Productos Digitales</span><span class="st">4/4</span></a></li>'),
])

# 4. Home EN
edit(os.path.join(B, "src", "pages", "index.astro"), [
    (f'<a class="cta ghost" href="/ebook/{S11}/">Read the latest chapter',
     f'<a class="cta ghost" href="/ebook/{S12}/">Read the latest chapter')
])

# 5. Home ES
edit(os.path.join(B, "src", "pages", "es", "index.astro"), [
    (f'<a class="cta ghost" href="/es/ebook/{S11}/">Leer el último capítulo',
     f'<a class="cta ghost" href="/es/ebook/{S12}/">Leer el último capítulo')
])

# 6. scripts/generate-pdf.mjs
edit(os.path.join(B, "scripts", "generate-pdf.mjs"), [
    (f"'/ebook/{S11}/'],", f"'/ebook/{S11}/', '/ebook/{S12}/'],"),
    (f"'/es/ebook/{S11}/'],", f"'/es/ebook/{S11}/', '/es/ebook/{S12}/'],"),
])

print("ALL INDEXES, NAVIGATION, HOME AND PDF ROUTES SUCCESSFULLY UPDATED FOR CHAPTER 12!")

