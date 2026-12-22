import os

B = r"D:\Proyectos personales\personal branding\living_book_astro"
S15 = "15-prioritizing-when-everything-is-urgent"
S14 = "14-when-a-project-becomes-a-product"

DEK_EN = "The business had already started organizing its work around products. All that was missing was for Technology and Finance to stop administering it as a series of projects."
DEK_ES = "El negocio ya había empezado a organizar su trabajo alrededor de productos. Lo único que faltaba era que Tecnología y Finanzas dejaran de administrarlo como una serie de proyectos."

DEK15_EN = "When every initiative claims to be critical, portfolio management ceases to be a list-ranking exercise and becomes an exercise in finite capacity and hard trade-offs."
DEK15_ES = "Cuando cada iniciativa afirma ser crítica, la gestión de carteras deja de ser un ejercicio de clasificación de listas y se convierte en un ejercicio de capacidad finita y compensaciones difíciles."


def edit(path, pairs):
    with open(path, "r", encoding="utf-8") as f:
        s = f.read()
    for old, new in pairs:
        assert s.count(old) == 1, f"Pattern count != 1 ({s.count(old)}) in {path}:\n{old[:140]}"
        s = s.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print("ok", path)


# 1. Unlock Chapter 14 -> 15
edit(os.path.join(B, "src", "content", "ebook", f"{S14}.mdx"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Next chapter &rarr;</div><div class="ctitle">15 — in development</div></div>',
     f'<a class="next" href="/ebook/{S15}/"><div class="dir">Next chapter &rarr;</div><div class="ctitle">15 — Prioritizing When Everything Is Urgent</div></a>')
])

edit(os.path.join(B, "src", "pages", "es", "ebook", S14, "index.astro"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">15 — en desarrollo</div></div>',
     f'<a class="next" href="/es/ebook/{S15}/"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">15 — Priorizar cuando todo es urgente</div></a>')
])

# 2. EN Index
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

card_15_en = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-15-ecommerce-holiday-delivery-calendar.jpg" alt="Chapter 15 hero">
      <span class="ch-num" aria-hidden="true">15</span>
      <div class="body">
        <p class="kicker">Part IV &middot; Products, Projects and Portfolios &mdash; Chapter 15</p>
        <h3><a href="/ebook/{S15}/">Prioritizing When Everything Is Urgent</a></h3>
        <p class="dek">{DEK15_EN}</p>
        <a class="link" href="/ebook/{S15}/">Read chapter 15 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.14</span>', '<span class="num" aria-hidden="true">0.15</span>'),
    ('Living edition 0.14 — 14 of ~20 chapters published — updated weekly', 'Living edition 0.15 — 15 of ~20 chapters published — updated weekly'),
    ('<div><b>14</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>', '<div><b>15</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>'),
    (f'<a href="/ebook/{S14}/">Chapter 14 of 20 (planned) &rarr;</a>', f'<a href="/ebook/{S15}/">Chapter 15 of 20 (planned) &rarr;</a>'),
    (card_14_en, card_15_en),
    ('<div class="partmeta"><b>Part IV — Products, Projects and Portfolios</b><span>2 of 4 published</span></div>',
     '<div class="partmeta"><b>Part IV — Products, Projects and Portfolios</b><span>3 of 4 published</span></div>'),
    ('<li><span class="n">15</span><span class="t locked">Prioritizing When Everything Is Urgent</span><span class="st">Upcoming</span></li>',
     f'<li class="published"><a href="/ebook/{S15}/"><span class="n">15</span><span class="t">Prioritizing When Everything Is Urgent</span><span class="st">Published</span></a></li>'),
    ('<li><b>Edition 0.14</b> Chapter 14 published — 9 Dec 2026</li>',
     '<li><b>Edition 0.15</b> Chapter 15 published — 22 Dec 2026</li>\n        <li><b>Edition 0.14</b> Chapter 14 published — 9 Dec 2026</li>'),
    ('Download PDF &mdash; Edition 0.14', 'Download PDF &mdash; Edition 0.15'),
    ('<li><a href="#toc"><span class="n">IV</span><span class="t">Products, Projects and Portfolios</span><span class="st">2/4</span></a></li>',
     '<li><a href="#toc"><span class="n">IV</span><span class="t">Products, Projects and Portfolios</span><span class="st">3/4</span></a></li>'),
])

# 3. ES Index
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

card_15_es = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-15-ecommerce-holiday-delivery-calendar.jpg" alt="Capítulo 15 hero">
      <span class="ch-num" aria-hidden="true">15</span>
      <div class="body">
        <p class="kicker">Parte IV &middot; Productos, Proyectos y Portafolios &mdash; Capítulo 15</p>
        <h3><a href="/es/ebook/{S15}/">Priorizar cuando todo es urgente</a></h3>
        <p class="dek">{DEK15_ES}</p>
        <a class="link" href="/es/ebook/{S15}/">Leer el capítulo 15 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "es", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.14</span>', '<span class="num" aria-hidden="true">0.15</span>'),
    ('Edición viva 0.14 — 14 de ~20 capítulos publicados — se actualiza cada semana', 'Edición viva 0.15 — 15 de ~20 capítulos publicados — se actualiza cada semana'),
    ('<div><b>14</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>', '<div><b>15</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>'),
    (f'<a href="/es/ebook/{S14}/">Capítulo 14 de 20 (planeados) &rarr;</a>', f'<a href="/es/ebook/{S15}/">Capítulo 15 de 20 (planeados) &rarr;</a>'),
    (card_14_es, card_15_es),
    ('<div class="partmeta"><b>Parte IV — Productos, Proyectos y Portafolios</b><span>2 de 4 publicados</span></div>',
     '<div class="partmeta"><b>Parte IV — Productos, Proyectos y Portafolios</b><span>3 de 4 publicados</span></div>'),
    ('<li><span class="n">15</span><span class="t locked">Priorizar cuando todo es urgente</span><span class="st">Próximamente</span></li>',
     f'<li class="published"><a href="/es/ebook/{S15}/"><span class="n">15</span><span class="t">Priorizar cuando todo es urgente</span><span class="st">Publicado</span></a></li>'),
    ('<li><b>Edición 0.14</b> Capítulo 14 publicado — 9 dic 2026</li>',
     '<li><b>Edición 0.15</b> Capítulo 15 publicado — 22 dic 2026</li>\n        <li><b>Edición 0.14</b> Capítulo 14 publicado — 9 dic 2026</li>'),
    ('Descargar PDF &mdash; Edición 0.14', 'Descargar PDF &mdash; Edición 0.15'),
    ('<li><a href="#toc"><span class="n">IV</span><span class="t">Productos, Proyectos y Portafolios</span><span class="st">2/4</span></a></li>',
     '<li><a href="#toc"><span class="n">IV</span><span class="t">Productos, Proyectos y Portafolios</span><span class="st">3/4</span></a></li>'),
])

# 4. Home EN
edit(os.path.join(B, "src", "pages", "index.astro"), [
    (f'<a class="cta ghost" href="/ebook/{S14}/">Read the latest chapter',
     f'<a class="cta ghost" href="/ebook/{S15}/">Read the latest chapter')
])

# 5. Home ES
edit(os.path.join(B, "src", "pages", "es", "index.astro"), [
    (f'<a class="cta ghost" href="/es/ebook/{S14}/">Leer el último capítulo',
     f'<a class="cta ghost" href="/es/ebook/{S15}/">Leer el último capítulo')
])

# 6. generate-pdf.mjs
edit(os.path.join(B, "scripts", "generate-pdf.mjs"), [
    (f"'/ebook/{S14}/'],",
     f"'/ebook/{S14}/', '/ebook/{S15}/'],"),
    (f"'/es/ebook/{S14}/'],",
     f"'/es/ebook/{S14}/', '/es/ebook/{S15}/'],"),
])