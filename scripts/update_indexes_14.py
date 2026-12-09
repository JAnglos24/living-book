import os

B = r"D:\Proyectos personales\personal branding\living_book_astro"
S14 = "14-when-a-project-becomes-a-product"
S13 = "13-product-and-project-are-not-enemies"

DEK_EN = "The business had already started organizing its work around products. All that was missing was for Technology and Finance to stop administering it as a series of projects."
DEK_ES = "El negocio ya había empezado a organizar su trabajo alrededor de productos. Lo único que faltaba era que Tecnología y Finanzas dejaran de administrarlo como una serie de proyectos."


def edit(path, pairs):
    with open(path, "r", encoding="utf-8") as f:
        s = f.read()
    for old, new in pairs:
        assert s.count(old) == 1, f"Pattern count != 1 ({s.count(old)}) in {path}:\n{old[:140]}"
        s = s.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print("ok", path)


# 1. Unlock Chapter 13 -> 14
edit(os.path.join(B, "src", "content", "ebook", f"{S13}.mdx"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Next chapter &rarr;</div><div class="ctitle">14 — in development</div></div>',
     f'<a class="next" href="/ebook/{S14}/"><div class="dir">Next chapter &rarr;</div><div class="ctitle">14 — When a Project Becomes a Product</div></a>')
])

edit(os.path.join(B, "src", "pages", "es", "ebook", S13, "index.astro"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">14 — en desarrollo</div></div>',
     f'<a class="next" href="/es/ebook/{S14}/"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">14 — Cuando un proyecto se convierte en producto</div></a>')
])

# 2. EN Index
card_13_en = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-13-drafting-table-review.jpg" alt="Chapter 13 hero">
      <span class="ch-num" aria-hidden="true">13</span>
      <div class="body">
        <p class="kicker">Part IV &middot; Products, Projects and Portfolios &mdash; Chapter 13</p>
        <h3><a href="/ebook/{S13}/">Product and Project Are Not Enemies</a></h3>
        <p class="dek">A project closes when its work is done. A product keeps asking whether that work is still worth doing — most of us learn both without ever changing careers.</p>
        <a class="link" href="/ebook/{S13}/">Read chapter 13 &rarr;</a>
      </div>
    </article>'''

card_14_en = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-14-warehouse-fulfillment-control-desk.jpg" alt="Chapter 14 hero">
      <span class="ch-num" aria-hidden="true">14</span>
      <div class="body">
        <p class="kicker">Part IV &middot; Products, Projects and Portfolios &mdash; Chapter 14</p>
        <h3><a href="/ebook/{S14}/">When a Project Becomes a Product</a></h3>
        <p class="dek">{DEK_EN}</p>
        <a class="link" href="/ebook/{S14}/">Read chapter 14 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.13</span>', '<span class="num" aria-hidden="true">0.14</span>'),
    ('Living edition 0.13 — 13 of ~20 chapters published — updated weekly', 'Living edition 0.14 — 14 of ~20 chapters published — updated weekly'),
    ('<div><b>13</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>', '<div><b>14</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>'),
    (f'<a href="/ebook/{S13}/">Chapter 13 of 20 (planned) &rarr;</a>', f'<a href="/ebook/{S14}/">Chapter 14 of 20 (planned) &rarr;</a>'),
    (card_13_en, card_14_en),
    ('<div class="partmeta"><b>Part IV — Products, Projects and Portfolios</b><span>1 of 4 published</span></div>',
     '<div class="partmeta"><b>Part IV — Products, Projects and Portfolios</b><span>2 of 4 published</span></div>'),
    ('<li><span class="n">14</span><span class="t locked">When a Project Becomes a Product</span><span class="st">Upcoming</span></li>',
     f'<li class="published"><a href="/ebook/{S14}/"><span class="n">14</span><span class="t">When a Project Becomes a Product</span><span class="st">Published</span></a></li>'),
    ('<li><b>Edition 0.13</b> Chapter 13 published — 3 Dec 2026</li>',
     '<li><b>Edition 0.14</b> Chapter 14 published — 9 Dec 2026</li>\n        <li><b>Edition 0.13</b> Chapter 13 published — 3 Dec 2026</li>'),
    ('Download PDF &mdash; Edition 0.13', 'Download PDF &mdash; Edition 0.14'),
    ('<li><a href="#toc"><span class="n">IV</span><span class="t">Products, Projects and Portfolios</span><span class="st">1/4</span></a></li>',
     '<li><a href="#toc"><span class="n">IV</span><span class="t">Products, Projects and Portfolios</span><span class="st">2/4</span></a></li>'),
])

# 3. ES Index
card_13_es = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-13-drafting-table-review.jpg" alt="Capítulo 13 hero">
      <span class="ch-num" aria-hidden="true">13</span>
      <div class="body">
        <p class="kicker">Parte IV &middot; Productos, Proyectos y Portafolios &mdash; Capítulo 13</p>
        <h3><a href="/es/ebook/{S13}/">Producto y proyecto no son enemigos</a></h3>
        <p class="dek">Un proyecto termina cuando su trabajo concluye. Un producto sigue preguntando si ese trabajo todavía vale la pena — casi todos aprendemos ambos sin cambiar de carrera.</p>
        <a class="link" href="/es/ebook/{S13}/">Leer el capítulo 13 &rarr;</a>
      </div>
    </article>'''

card_14_es = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-14-warehouse-fulfillment-control-desk.jpg" alt="Capítulo 14 hero">
      <span class="ch-num" aria-hidden="true">14</span>
      <div class="body">
        <p class="kicker">Parte IV &middot; Productos, Proyectos y Portafolios &mdash; Capítulo 14</p>
        <h3><a href="/es/ebook/{S14}/">Cuando un proyecto se convierte en producto</a></h3>
        <p class="dek">{DEK_ES}</p>
        <a class="link" href="/es/ebook/{S14}/">Leer el capítulo 14 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "es", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.13</span>', '<span class="num" aria-hidden="true">0.14</span>'),
    ('Edición viva 0.13 — 13 de ~20 capítulos publicados — se actualiza cada semana', 'Edición viva 0.14 — 14 de ~20 capítulos publicados — se actualiza cada semana'),
    ('<div><b>13</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>', '<div><b>14</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>'),
    (f'<a href="/es/ebook/{S13}/">Capítulo 13 de 20 (planeados) &rarr;</a>', f'<a href="/es/ebook/{S14}/">Capítulo 14 de 20 (planeados) &rarr;</a>'),
    (card_13_es, card_14_es),
    ('<div class="partmeta"><b>Parte IV — Productos, Proyectos y Portafolios</b><span>1 de 4 publicados</span></div>',
     '<div class="partmeta"><b>Parte IV — Productos, Proyectos y Portafolios</b><span>2 de 4 publicados</span></div>'),
    ('<li><span class="n">14</span><span class="t locked">Cuando un proyecto se convierte en producto</span><span class="st">Próximamente</span></li>',
     f'<li class="published"><a href="/es/ebook/{S14}/"><span class="n">14</span><span class="t">Cuando un proyecto se convierte en producto</span><span class="st">Publicado</span></a></li>'),
    ('<li><b>Edición 0.13</b> Capítulo 13 publicado — 3 dic 2026</li>',
     '<li><b>Edición 0.14</b> Capítulo 14 publicado — 9 dic 2026</li>\n        <li><b>Edición 0.13</b> Capítulo 13 publicado — 3 dic 2026</li>'),
    ('Descargar PDF &mdash; Edición 0.13', 'Descargar PDF &mdash; Edición 0.14'),
    ('<li><a href="#toc"><span class="n">IV</span><span class="t">Productos, Proyectos y Portafolios</span><span class="st">1/4</span></a></li>',
     '<li><a href="#toc"><span class="n">IV</span><span class="t">Productos, Proyectos y Portafolios</span><span class="st">2/4</span></a></li>'),
])

# 4. Home EN
edit(os.path.join(B, "src", "pages", "index.astro"), [
    (f'<a class="cta ghost" href="/ebook/{S13}/">Read the latest chapter',
     f'<a class="cta ghost" href="/ebook/{S14}/">Read the latest chapter')
])

# 5. Home ES
edit(os.path.join(B, "src", "pages", "es", "index.astro"), [
    (f'<a class="cta ghost" href="/es/ebook/{S13}/">Leer el último capítulo',
     f'<a class="cta ghost" href="/es/ebook/{S14}/">Leer el último capítulo')
])

# 6. generate-pdf.mjs
edit(os.path.join(B, "scripts", "generate-pdf.mjs"), [
    ("'/ebook/13-product-and-project-are-not-enemies/'],",
     f"'/ebook/13-product-and-project-are-not-enemies/', '/ebook/{S14}/'],"),
    ("'/es/ebook/13-product-and-project-are-not-enemies/'],",
     f"'/es/ebook/13-product-and-project-are-not-enemies/', '/es/ebook/{S14}/'],"),
])
