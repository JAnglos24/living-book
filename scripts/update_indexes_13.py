import os

B = r"D:\Proyectos personales\personal branding\living_book_astro"
S13 = "13-product-and-project-are-not-enemies"
S12 = "12-shipping-without-losing-the-argument"

DEK_EN = "A project closes when its work is done. A product keeps asking whether that work is still worth doing — most of us learn both without ever changing careers."
DEK_ES = "Un proyecto termina cuando su trabajo concluye. Un producto sigue preguntando si ese trabajo todavía vale la pena — casi todos aprendemos ambos sin cambiar de carrera."

def edit(path, pairs):
    with open(path, "r", encoding="utf-8") as f:
        s = f.read()
    for old, new in pairs:
        assert s.count(old) == 1, f"Pattern count != 1 ({s.count(old)}) in {path}:\n{old[:140]}"
        s = s.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print("ok", path)

# 1. Unlock Chapter 12 -> 13
edit(os.path.join(B, "src", "content", "ebook", f"{S12}.mdx"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Next chapter &rarr;</div><div class="ctitle">13 — in development</div></div>',
     f'<a class="next" href="/ebook/{S13}/"><div class="dir">Next chapter &rarr;</div><div class="ctitle">13 — Product and Project Are Not Enemies</div></a>')
])

edit(os.path.join(B, "src", "pages", "es", "ebook", S12, "index.astro"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">13 — en desarrollo</div></div>',
     f'<a class="next" href="/es/ebook/{S13}/"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">13 — Producto y proyecto no son enemigos</div></a>')
])

# 2. EN Index
card_12_en = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-12-production-line-molds.jpg" alt="Chapter 12 hero">
      <span class="ch-num" aria-hidden="true">12</span>
      <div class="body">
        <p class="kicker">Part III &middot; Building Digital Products &mdash; Chapter 12</p>
        <h3><a href="/ebook/{S12}/">Shipping Without Losing the Argument</a></h3>
        <p class="dek">The launch is an operational event; the evidence that follows decides whether the product can keep its promise.</p>
        <a class="link" href="/ebook/{S12}/">Read chapter 12 &rarr;</a>
      </div>
    </article>'''

card_13_en = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-13-drafting-table-review.jpg" alt="Chapter 13 hero">
      <span class="ch-num" aria-hidden="true">13</span>
      <div class="body">
        <p class="kicker">Part IV &middot; Products, Projects and Portfolios &mdash; Chapter 13</p>
        <h3><a href="/ebook/{S13}/">Product and Project Are Not Enemies</a></h3>
        <p class="dek">{DEK_EN}</p>
        <a class="link" href="/ebook/{S13}/">Read chapter 13 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.12</span>', '<span class="num" aria-hidden="true">0.13</span>'),
    ('Living edition 0.12 — 12 of ~20 chapters published — updated weekly', 'Living edition 0.13 — 13 of ~20 chapters published — updated weekly'),
    ('<div><b>12</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>', '<div><b>13</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>'),
    (f'<a href="/ebook/{S12}/">Chapter 12 of 20 (planned) &rarr;</a>', f'<a href="/ebook/{S13}/">Chapter 13 of 20 (planned) &rarr;</a>'),
    (card_12_en, card_13_en),
    ('<div class="partmeta"><b>Part IV — Products, Projects and Portfolios</b><span>0 of 4 published</span></div>',
     '<div class="partmeta"><b>Part IV — Products, Projects and Portfolios</b><span>1 of 4 published</span></div>'),
    ('<li><span class="n">13</span><span class="t locked">Product and Project Are Not Enemies</span><span class="st">Upcoming</span></li>',
     f'<li class="published"><a href="/ebook/{S13}/"><span class="n">13</span><span class="t">Product and Project Are Not Enemies</span><span class="st">Published</span></a></li>'),
    ('<li><b>Edition 0.12</b> Chapter 12 published — 26 Nov 2026</li>',
     '<li><b>Edition 0.13</b> Chapter 13 published — 3 Dec 2026</li>\n        <li><b>Edition 0.12</b> Chapter 12 published — 26 Nov 2026</li>'),
    ('Download PDF &mdash; Edition 0.12', 'Download PDF &mdash; Edition 0.13'),
    ('<li><a href="#toc"><span class="n">IV</span><span class="t">Products, Projects and Portfolios</span><span class="st">0/4</span></a></li>',
     '<li><a href="#toc"><span class="n">IV</span><span class="t">Products, Projects and Portfolios</span><span class="st">1/4</span></a></li>'),
])

# 3. ES Index
card_12_es = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-12-production-line-molds.jpg" alt="Capítulo 12 hero">
      <span class="ch-num" aria-hidden="true">12</span>
      <div class="body">
        <p class="kicker">Parte III &middot; Construir Productos Digitales &mdash; Capítulo 12</p>
        <h3><a href="/es/ebook/{S12}/">Lanzar sin perder el argumento</a></h3>
        <p class="dek">El lanzamiento es un evento operativo; la evidencia que sigue decide si el producto puede cumplir su promesa.</p>
        <a class="link" href="/es/ebook/{S12}/">Leer el capítulo 12 &rarr;</a>
      </div>
    </article>'''

card_13_es = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-13-drafting-table-review.jpg" alt="Capítulo 13 hero">
      <span class="ch-num" aria-hidden="true">13</span>
      <div class="body">
        <p class="kicker">Parte IV &middot; Productos, Proyectos y Portafolios &mdash; Capítulo 13</p>
        <h3><a href="/es/ebook/{S13}/">Producto y proyecto no son enemigos</a></h3>
        <p class="dek">{DEK_ES}</p>
        <a class="link" href="/es/ebook/{S13}/">Leer el capítulo 13 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "es", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.12</span>', '<span class="num" aria-hidden="true">0.13</span>'),
    ('Edición viva 0.12 — 12 de ~20 capítulos publicados — se actualiza cada semana', 'Edición viva 0.13 — 13 de ~20 capítulos publicados — se actualiza cada semana'),
    ('<div><b>12</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>', '<div><b>13</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>'),
    (f'<a href="/es/ebook/{S12}/">Capítulo 12 de 20 (planeados) &rarr;</a>', f'<a href="/es/ebook/{S13}/">Capítulo 13 de 20 (planeados) &rarr;</a>'),
    (card_12_es, card_13_es),
    ('<div class="partmeta"><b>Parte IV — Productos, Proyectos y Portafolios</b><span>0 de 4 publicados</span></div>',
     '<div class="partmeta"><b>Parte IV — Productos, Proyectos y Portafolios</b><span>1 de 4 publicados</span></div>'),
    ('<li><span class="n">13</span><span class="t locked">Producto y proyecto no son enemigos</span><span class="st">Próximamente</span></li>',
     f'<li class="published"><a href="/es/ebook/{S13}/"><span class="n">13</span><span class="t">Producto y proyecto no son enemigos</span><span class="st">Publicado</span></a></li>'),
    ('<li><b>Edición 0.12</b> Capítulo 12 publicado — 26 nov 2026</li>',
     '<li><b>Edición 0.13</b> Capítulo 13 publicado — 3 dic 2026</li>\n        <li><b>Edición 0.12</b> Capítulo 12 publicado — 26 nov 2026</li>'),
    ('Descargar PDF &mdash; Edición 0.12', 'Descargar PDF &mdash; Edición 0.13'),
    ('<li><a href="#toc"><span class="n">IV</span><span class="t">Productos, Proyectos y Portafolios</span><span class="st">0/4</span></a></li>',
     '<li><a href="#toc"><span class="n">IV</span><span class="t">Productos, Proyectos y Portafolios</span><span class="st">1/4</span></a></li>'),
])

# 4. Home EN
edit(os.path.join(B, "src", "pages", "index.astro"), [
    (f'<a class="cta ghost" href="/ebook/{S12}/">Read the latest chapter',
     f'<a class="cta ghost" href="/ebook/{S13}/">Read the latest chapter')
])

# 5. Home ES
edit(os.path.join(B, "src", "pages", "es", "index.astro"), [
    (f'<a class="cta ghost" href="/es/ebook/{S12}/">Leer el último capítulo',
     f'<a class="cta ghost" href="/es/ebook/{S13}/">Leer el último capítulo')
])

# 6. scripts/generate-pdf.mjs
edit(os.path.join(B, "scripts", "generate-pdf.mjs"), [
    (f"'/ebook/{S12}/'],", f"'/ebook/{S12}/', '/ebook/{S13}/'],"),
    (f"'/es/ebook/{S12}/'],", f"'/es/ebook/{S12}/', '/es/ebook/{S13}/'],"),
])

print("ALL INDEXES, NAVIGATION, HOME AND PDF ROUTES SUCCESSFULLY UPDATED FOR CHAPTER 13!")

