import os

B = r"D:\Proyectos personales\personal branding\living_book_astro"
S11 = "11-ux-as-a-structural-discipline"
S10 = "10-from-factory-floor-to-code"

DEK_EN = "Experience begins before the interface and keeps changing after delivery: from industrial prototypes to digital services."
DEK_ES = "La experiencia empieza antes de la interfaz y sigue cambiando después de la entrega: de los prototipos industriales a los servicios digitales."

def edit(path, pairs):
    with open(path, "r", encoding="utf-8") as f:
        s = f.read()
    for old, new in pairs:
        assert s.count(old) == 1, f"Pattern count != 1 ({s.count(old)}) in {path}:\n{old[:120]}"
        s = s.replace(old, new)
    with open(path, "w", encoding="utf-8") as f:
        f.write(s)
    print("ok", path)

# 1. Unlock Chapter 10 -> 11
edit(os.path.join(B, "src", "content", "ebook", f"{S10}.mdx"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Next chapter &rarr;</div><div class="ctitle">11 — in development</div></div>',
     f'<a class="next" href="/ebook/{S11}/"><div class="dir">Next chapter &rarr;</div><div class="ctitle">11 — UX as a Structural Discipline</div></a>')
])

edit(os.path.join(B, "src", "pages", "es", "ebook", S10, "index.astro"), [
    ('<div class="next locked" aria-disabled="true"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">11 — en desarrollo</div></div>',
     f'<a class="next" href="/es/ebook/{S11}/"><div class="dir">Siguiente capítulo &rarr;</div><div class="ctitle">11 — El UX como disciplina estructural</div></a>')
])

# 2. EN Index
card_10_en = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-10-bottle-cap-lineup.jpg" alt="Chapter 10 hero">
      <span class="ch-num" aria-hidden="true">10</span>
      <div class="body">
        <p class="kicker">Part III &middot; Building Digital Products &mdash; Chapter 10</p>
        <h3><a href="/ebook/{S10}/">From the Factory Floor to Code</a></h3>
        <p class="dek">How work gets organized to produce with quality, how it adapts when we don&#x27;t yet know the solution, and how we know the result serves the customer once it arrives.</p>
        <a class="link" href="/ebook/{S10}/">Read chapter 10 &rarr;</a>
      </div>
    </article>'''

card_11_en = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-11-studio-prototype-hands.jpg" alt="Chapter 11 hero">
      <span class="ch-num" aria-hidden="true">11</span>
      <div class="body">
        <p class="kicker">Part III &middot; Building Digital Products &mdash; Chapter 11</p>
        <h3><a href="/ebook/{S11}/">UX as a Structural Discipline</a></h3>
        <p class="dek">{DEK_EN}</p>
        <a class="link" href="/ebook/{S11}/">Read chapter 11 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.10</span>', '<span class="num" aria-hidden="true">0.11</span>'),
    ('Living edition 0.10 — 10 of ~20 chapters published — updated weekly', 'Living edition 0.11 — 11 of ~20 chapters published — updated weekly'),
    ('<div><b>10</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>', '<div><b>11</b><span>CHAPTERS PUBLISHED<br>AS OF THIS EDITION</span></div>'),
    (f'<a href="/ebook/{S10}/">Chapter 10 of 20 (planned) &rarr;</a>', f'<a href="/ebook/{S11}/">Chapter 11 of 20 (planned) &rarr;</a>'),
    (card_10_en, card_11_en),
    ('<div class="partmeta"><b>Part III — Building Digital Products</b><span>2 of 4 published</span></div>',
     '<div class="partmeta"><b>Part III — Building Digital Products</b><span>3 of 4 published</span></div>'),
    ('<li><span class="n">11</span><span class="t locked">UX as a Load-Bearing Discipline</span><span class="st">Upcoming</span></li>',
     f'<li class="published"><a href="/ebook/{S11}/"><span class="n">11</span><span class="t">UX as a Structural Discipline</span><span class="st">Published</span></a></li>'),
    ('<li><b>Edition 0.10</b> Chapter 10 published — 11 Nov 2026</li>',
     '<li><b>Edition 0.11</b> Chapter 11 published — 17 Nov 2026</li>\n        <li><b>Edition 0.10</b> Chapter 10 published — 11 Nov 2026</li>'),
    ('Download PDF &mdash; Edition 0.10', 'Download PDF &mdash; Edition 0.11'),
    ('<li><a href="#toc"><span class="n">III</span><span class="t">Building Digital Products</span><span class="st">2/4</span></a></li>',
     '<li><a href="#toc"><span class="n">III</span><span class="t">Building Digital Products</span><span class="st">3/4</span></a></li>'),
])

# 3. ES Index
card_10_es = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-10-bottle-cap-lineup.jpg" alt="Capítulo 10 hero">
      <span class="ch-num" aria-hidden="true">10</span>
      <div class="body">
        <p class="kicker">Parte III &middot; Construir Productos Digitales &mdash; Capítulo 10</p>
        <h3><a href="/es/ebook/{S10}/">De la fábrica al código</a></h3>
        <p class="dek">Cómo se organiza el trabajo para producir con calidad, cómo se adapta cuando todavía no conocemos la solución, y cómo sabemos que el resultado sirve una vez que llega al cliente.</p>
        <a class="link" href="/es/ebook/{S10}/">Leer el capítulo 10 &rarr;</a>
      </div>
    </article>'''

card_11_es = f'''<article class="chapcard">
      <img class="bg-img" src="/assets/chapter-11-studio-prototype-hands.jpg" alt="Capítulo 11 hero">
      <span class="ch-num" aria-hidden="true">11</span>
      <div class="body">
        <p class="kicker">Parte III &middot; Construir Productos Digitales &mdash; Capítulo 11</p>
        <h3><a href="/es/ebook/{S11}/">El UX como disciplina estructural</a></h3>
        <p class="dek">{DEK_ES}</p>
        <a class="link" href="/es/ebook/{S11}/">Leer el capítulo 11 &rarr;</a>
      </div>
    </article>'''

edit(os.path.join(B, "src", "pages", "es", "ebook", "index.astro"), [
    ('<span class="num" aria-hidden="true">0.10</span>', '<span class="num" aria-hidden="true">0.11</span>'),
    ('Edición viva 0.10 — 10 de ~20 capítulos publicados — se actualiza cada semana', 'Edición viva 0.11 — 11 de ~20 capítulos publicados — se actualiza cada semana'),
    ('<div><b>10</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>', '<div><b>11</b><span>CAPÍTULOS PUBLICADOS<br>EN ESTA EDICIÓN</span></div>'),
    (f'<a href="/es/ebook/{S10}/">Capítulo 10 de 20 (planeados) &rarr;</a>', f'<a href="/es/ebook/{S11}/">Capítulo 11 de 20 (planeados) &rarr;</a>'),
    (card_10_es, card_11_es),
    ('<div class="partmeta"><b>Parte III — Construir Productos Digitales</b><span>2 de 4 publicados</span></div>',
     '<div class="partmeta"><b>Parte III — Construir Productos Digitales</b><span>3 de 4 publicados</span></div>'),
    ('<li><span class="n">11</span><span class="t locked">El UX como disciplina estructural</span><span class="st">Próximamente</span></li>',
     f'<li class="published"><a href="/es/ebook/{S11}/"><span class="n">11</span><span class="t">El UX como disciplina estructural</span><span class="st">Publicado</span></a></li>'),
    ('<li><b>Edición 0.10</b> Capítulo 10 publicado — 11 nov 2026</li>',
     '<li><b>Edición 0.11</b> Capítulo 11 publicado — 17 nov 2026</li>\n        <li><b>Edición 0.10</b> Capítulo 10 publicado — 11 nov 2026</li>'),
    ('Descargar PDF &mdash; Edición 0.10', 'Descargar PDF &mdash; Edición 0.11'),
    ('<li><a href="#toc"><span class="n">III</span><span class="t">Construir Productos Digitales</span><span class="st">2/4</span></a></li>',
     '<li><a href="#toc"><span class="n">III</span><span class="t">Construir Productos Digitales</span><span class="st">3/4</span></a></li>'),
])

# 4. Home EN
edit(os.path.join(B, "src", "pages", "index.astro"), [
    (f'<a class="cta ghost" href="/ebook/{S10}/">Read the latest chapter',
     f'<a class="cta ghost" href="/ebook/{S11}/">Read the latest chapter')
])

# 5. Home ES
edit(os.path.join(B, "src", "pages", "es", "index.astro"), [
    (f'<a class="cta ghost" href="/es/ebook/{S10}/">Leer el último capítulo',
     f'<a class="cta ghost" href="/es/ebook/{S11}/">Leer el último capítulo')
])

# 6. scripts/generate-pdf.mjs
edit(os.path.join(B, "scripts", "generate-pdf.mjs"), [
    (f"'/ebook/{S10}/'],", f"'/ebook/{S10}/', '/ebook/{S11}/'],"),
    (f"'/es/ebook/{S10}/'],", f"'/es/ebook/{S10}/', '/es/ebook/{S11}/'],"),
])

print("ALL INDEXES, NAVIGATION, HOME AND PDF ROUTES SUCCESSFULLY UPDATED FOR CHAPTER 11!")

