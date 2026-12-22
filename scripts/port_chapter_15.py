import os
import re
from PIL import Image

ROOT = r"D:\Proyectos personales\personal branding"
SRC = os.path.join(ROOT, "Living book", "Chapter15")
SITE = os.path.join(ROOT, "living_book_astro")
ASSETS = os.path.join(SITE, "public", "assets")

EN_SRC = os.path.join(SRC, "ebook-chapter-15.html")
ES_SRC = os.path.join(SRC, "es-ebook-chapter-15.html")
SLUG = "15-prioritizing-when-everything-is-urgent"
EN_DEST = os.path.join(SITE, "src", "content", "ebook", SLUG + ".mdx")
ES_DEST_DIR = os.path.join(SITE, "src", "pages", "es", "ebook", SLUG)
ES_DEST = os.path.join(ES_DEST_DIR, "index.astro")
os.makedirs(ES_DEST_DIR, exist_ok=True)
os.makedirs(ASSETS, exist_ok=True)

DIMS = {}
for fn in os.listdir(ASSETS):
    if fn.startswith("chapter-15-") and fn.endswith((".jpg", ".png")):
        try:
            im = Image.open(os.path.join(ASSETS, fn))
            DIMS[fn] = im.size
        except Exception:
            pass
print(f"Loaded {len(DIMS)} Chapter 15 image dimensions from public/assets")

def read_html(path):
    for enc in ["utf-8", "windows-1252", "latin-1"]:
        try:
            with open(path, "r", encoding=enc) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def extract_body(content):
    m = re.search(r"<body[^>]*>(.*)</body>", content, re.DOTALL)
    body = m.group(1).strip() if m else content
    return re.sub(r"<script.*?</script>", "", body, flags=re.DOTALL).strip()

def remove_unwanted(content):
    return re.sub(r'<div class="preview-note">.*?</div>', "", content, flags=re.DOTALL).strip()

def fix_images(body):
    def repl(m):
        tag = m.group(0)
        m_src = re.search(r'src="/assets/([^"]+)"', tag)
        if m_src and m_src.group(1) in DIMS:
            w, h = DIMS[m_src.group(1)]
            tag = re.sub(r'width="\d+"', f'width="{w}"', tag)
            tag = re.sub(r'height="\d+"', f'height="{h}"', tag)
        return tag
    return re.sub(r'<img [^>]*src="/assets/chapter-15-[^>]*>', repl, body)

def fix_links(body, lang):
    es = lang == "es"
    pre = "/es" if es else ""
    ebook_file = "es-ebook-chapter-" if es else "ebook-chapter-"
    slugs = {
        "01": "01-what-can-industrial-design-teach",
        "02": "02-product-strategy-materials-cost-of-a-decision",
        "03": "03-what-a-production-line-teaches-about-architecture",
        "04": "04-the-product-is-never-just-the-object",
        "05": "05-digital-materials-apis-data-and-constraints",
        "06": "06-designing-for-maintenance-not-just-launch",
        "07": "07-interfaces-as-tolerances",
        "08": "08-what-breaks-when-you-scale-a-product",
        "09": "09-engineering-excellence-as-a-product-decision",
        "10": "10-from-factory-floor-to-code",
        "11": "11-ux-as-a-structural-discipline",
        "12": "12-shipping-without-losing-the-argument",
        "13": "13-product-and-project-are-not-enemies",
        "14": "14-when-a-project-becomes-a-product",
        "15": SLUG,
    }
    for n, s in slugs.items():
        body = body.replace(f'href="{ebook_file}{n}.html"', f'href="{pre}/ebook/{s}/"')
        body = body.replace(f'href="ebook-chapter-{n}.html"', f'href="/ebook/{s}/"')
        body = body.replace(f'href="es-ebook-chapter-{n}.html"', f'href="/es/ebook/{s}/"')
    body = body.replace('href="es-ebook.html"', 'href="/es/ebook/"').replace('href="ebook.html"', 'href="/ebook/"')
    body = body.replace('href="es-author.html"', 'href="/es/author/"').replace('href="author.html"', 'href="/author/"')
    body = body.replace('href="es-contact.html"', 'href="/es/contacto/"').replace('href="contact.html"', 'href="/contact/"')
    return body

def topbar(lang):
    if lang == "en":
        return f"""<div class="topbar">
  <div class="wrap row">
    <a class="home" href="/">JAS</a>
    <div class="chapmeta"><b>Chapter 15</b><span>Prioritizing When Everything Is Urgent</span></div>
    <nav aria-label="Book">
      <a href="/ebook/">Contents</a>
      <a href="/author/">Author</a>
    </nav>
    <div class="lang" role="group" aria-label="Language"><a href="/ebook/{SLUG}/" aria-current="page">EN</a><span aria-hidden="true">/</span><a href="/es/ebook/{SLUG}/" hreflang="es">ES</a></div>
    <button class="toc-btn" id="tocBtn" aria-haspopup="dialog" aria-controls="tocPanel">Contents</button>
  </div>
  <div class="progress" aria-hidden="true"><i id="progressBar"></i></div>
</div>"""
    return f"""<div class="topbar">
  <div class="wrap row">
    <a class="home" href="/es/">JAS</a>
    <div class="chapmeta"><b>Capítulo 15</b><span>Priorizar cuando todo es urgente</span></div>
    <nav aria-label="Libro">
      <a href="/es/ebook/">Contenido</a>
      <a href="/es/author/">Autor</a>
    </nav>
    <div class="lang" role="group" aria-label="Idioma"><a href="/ebook/{SLUG}/" hreflang="en">EN</a><span aria-hidden="true">/</span><a href="/es/ebook/{SLUG}/" aria-current="page">ES</a></div>
    <button class="toc-btn" id="tocBtn" aria-haspopup="dialog" aria-controls="tocPanel">Contenido</button>
  </div>
  <div class="progress" aria-hidden="true"><i id="progressBar"></i></div>
</div>"""

def clean_svg(body):
    def clean_svg_tag(m):
        svg_content = m.group(0)
        svg_content = re.sub(r'\s+style="[^"]*"', '', svg_content)
        svg_content = re.sub(r'\s+class="[^"]*"', '', svg_content)
        return svg_content
    return re.sub(r'<svg[^>]*>.*?</svg>', clean_svg_tag, body, flags=re.DOTALL)

def build_body(path, lang):
    raw = read_html(path)
    body = remove_unwanted(extract_body(raw))
    if lang == "en":
        body = body.replace("<span>Status: draft</span>", "<span>Status: published</span>")
    else:
        body = body.replace("<span>Estado: borrador</span>", "<span>Estado: publicado</span>")
    body = re.sub(r'<div class="topbar">.*?<div class="progress".*?</div>\s*</div>', topbar(lang), body, count=1, flags=re.DOTALL)
    body = fix_images(body)
    body = fix_links(body, lang)
    body = clean_svg(body)
    return body

SUMMARY_EN = "When every initiative claims priority one, the portfolio ceases to function. True prioritization requires structural constraints, explicit filters, and the courage to say no before the system breaks."
SUMMARY_ES = "Cuando cada iniciativa reclama la prioridad número uno, el portafolio deja de funcionar. La verdadera priorización exige restricciones estructurales, filtros explícitos y el valor de decir que no antes de que el sistema colapse."

en_body = build_body(EN_SRC, "en")
en_body = re.sub(r"<br(?!\s*/)>", "<br />", en_body)
en_body = re.sub(r"<!--(.*?)-->", r"{/*\1*/}", en_body, flags=re.DOTALL)
en_mdx = f"""---
chapter: 15
title: "Prioritizing When Everything Is Urgent"
status: "published"
published_at: 2026-12-22
summary: "{SUMMARY_EN}"
og_image: "/assets/chapter-15-ecommerce-holiday-delivery-calendar.jpg"
hero_image: "/assets/chapter-15-ecommerce-holiday-delivery-calendar.jpg"
keywords: "portfolio prioritization, WSJF, RICE, MoSCoW, Kano model, stakeholder management, capacity planning, cost of delay, urgency, product strategy"
---

{en_body}
"""
with open(EN_DEST, "w", encoding="utf-8") as f:
    f.write(en_mdx)
print("EN ->", EN_DEST)

es_body = build_body(ES_SRC, "es")
es_astro = f"""---
import Layout from '../../../../layouts/Layout.astro';
import editorialCss from '../../../../styles/chapter-editorial.css?raw';
const title = "Capítulo 15 — Priorizar cuando todo es urgente · Pensar en Productos, Construir Sistemas";
const summary = "{SUMMARY_ES}";
---
<Layout
  title={{title}}
  description={{summary}}
  ogImage="/assets/chapter-15-ecommerce-holiday-delivery-calendar.jpg"
  ogType="article"
  ogUrl="https://www.jasosal.com/es/ebook/{SLUG}/"
>
<Fragment set:html={{`<style>${{editorialCss}}</style>`}} />

{es_body}

<script is:inline>
(function(){{
  var bar=document.getElementById('progressBar');
  function onScroll(){{
    var h=document.documentElement, p=(h.scrollTop)/(h.scrollHeight-h.clientHeight)*100;
    if(bar) bar.style.setProperty('--p', p+'%');
  }}
  document.addEventListener('scroll', onScroll, {{passive:true}}); onScroll();
  var tocBtn=document.getElementById('tocBtn');
  if(tocBtn){{ tocBtn.addEventListener('click', function(){{ window.location.href='/es/ebook/#toc'; }}); }}
}})();
</script>
</Layout>
"""
with open(ES_DEST, "w", encoding="utf-8") as f:
    f.write(es_astro)
print("ES ->", ES_DEST)