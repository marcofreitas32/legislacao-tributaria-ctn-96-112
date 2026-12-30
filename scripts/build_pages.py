# -*- coding: utf-8 -*-
"""Gera index.html único — estudo contínuo com âncoras (#capitulo-1, #simulado, …)."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

FONT_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500"
    "&family=Plus+Jakarta+Sans:ital,wght@0,400;0,500;0,600;0,700;1,400"
    "&display=swap"
)

# (rótulo menu, id âncora)
NAV = [
    ("Início", "#inicio", None),
    ("Capítulos", None, [
        ("1. Fontes (96–100)", "#capitulo-1"),
        ("2. Vigência (101–104)", "#capitulo-2"),
        ("3. Aplicação (105–106)", "#capitulo-3"),
        ("4. Interpretação (107, 109–112)", "#capitulo-4"),
        ("5. Integração (108)", "#capitulo-5"),
    ]),
    ("Prática", None, [
        ("Simulado FGV (30 questões)", "#simulado"),
        ("Flashcards", "#flashcards"),
        ("Exercícios guiados", "#exercicios"),
    ]),
    ("Referências", None, [
        ("Quadro-síntese", "#sintese"),
        ("Glossário", "#glossario"),
        ("Fontes oficiais", "#fontes"),
    ]),
]

SECTION_SOURCES = [
    ("capitulo-1", "capitulo-1.html", "Capítulo 1"),
    ("capitulo-2", "capitulo-2.html", "Capítulo 2"),
    ("capitulo-3", "capitulo-3.html", "Capítulo 3"),
    ("capitulo-4", "capitulo-4.html", "Capítulo 4"),
    ("capitulo-5", "capitulo-5.html", "Capítulo 5"),
    ("simulado", "simulado.html", "Simulado"),
    ("flashcards", "flashcards.html", "Flashcards"),
    ("exercicios", "exercicios.html", "Exercícios"),
    ("sintese", "sintese.html", "Síntese"),
    ("glossario", "glossario.html", "Glossário"),
    ("fontes", "fontes.html", "Fontes"),
]

# Após migração, fontes podem ser só index.html — usa estas cópias embutidas se faltar arquivo.
LEGACY_REMOVE = [
    "capitulo-1.html",
    "capitulo-2.html",
    "capitulo-3.html",
    "capitulo-4.html",
    "capitulo-5.html",
    "simulado.html",
    "flashcards.html",
    "exercicios.html",
    "sintese.html",
    "glossario.html",
    "fontes.html",
]


def static_nav() -> str:
    parts = ['<ul class="site-nav" id="site-nav-list">']
    for label, href, children in NAV:
        if children:
            parts.append(f'<li class="nav-group"><span class="nav-group-label">{label}</span><ul>')
            for cl, ch in children:
                parts.append(f'<li><a href="{ch}" data-anchor>{cl}</a></li>')
            parts.append("</ul></li>")
        else:
            icon = '<span aria-hidden="true">⌂ </span>' if href == "#inicio" else ""
            parts.append(f'<li><a href="{href}" data-anchor>{icon}{label}</a></li>')
    parts.append("</ul>")
    return "\n      ".join(parts)


def footer_html() -> str:
    return """
  <footer class="site-footer">
    <div class="footer-grid">
      <div class="footer-brand">
        <span class="brand-badge brand-badge--sm" aria-hidden="true">§</span>
        <p><strong>Legislação Tributária</strong> · CTN arts. 96 a 112</p>
        <p class="footer-muted">Estudo contínuo em página única · GitHub Pages</p>
      </div>
      <div>
        <p class="footer-heading">Ir para</p>
        <ul class="footer-links">
          <li><a href="#capitulo-1">Capítulo 1</a></li>
          <li><a href="#simulado">Simulado</a></li>
          <li><a href="#sintese">Quadro-síntese</a></li>
        </ul>
      </div>
      <div>
        <p class="footer-heading">Referência</p>
        <ul class="footer-links">
          <li><a href="#fontes">Fontes oficiais</a></li>
          <li><a href="https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm" target="_blank" rel="noopener">CTN Planalto</a></li>
          <li><a href="https://github.com/marcofreitas32/legislacao-tributaria-ctn-96-112" target="_blank" rel="noopener">Repositório</a></li>
        </ul>
      </div>
    </div>
    <p class="footer-bottom">© 2026 · Material educacional · Não substitui orientação jurídica.</p>
  </footer>"""


def extract_panel_html(file_rel: str) -> str:
    path = ROOT / file_rel
    if not path.is_file():
        return ""
    text = path.read_text(encoding="utf-8")
    m = re.search(r"<section class=\"panel\">(.*?)</section>", text, re.DOTALL)
    if not m:
        return ""
    inner = m.group(1).strip()
    inner = re.sub(r"<nav class=\"chapter-pager\".*?</nav>", "", inner, flags=re.DOTALL)
    inner = re.sub(
        r'href="simulado\.html#(cap\d+)"',
        r'href="#simulado" data-quiz-jump="\1"',
        inner,
    )
    inner = re.sub(r'href="simulado\.html"', 'href="#simulado"', inner)
    return inner


def wrap_section(section_id: str, kicker: str, inner_html: str) -> str:
    if not inner_html:
        return f'<!-- seção {section_id}: conteúdo ausente -->'
    if 'id="' not in inner_html[:200]:
        inner_html = inner_html.replace("<h2", f'<h2 id="{section_id}-heading"', 1)
    return f"""
      <section id="{section_id}" class="study-section panel" aria-labelledby="{section_id}-heading">
        {inner_html}
      </section>"""


def hero_block() -> str:
    return """
      <section id="inicio" class="hero-premium study-section" aria-label="Introdução">
        <span class="hero-badge">Receita Federal 2027 · FGV · Página única</span>
        <h2 id="inicio-heading">Legislação Tributária — CTN arts. 96 a 112</h2>
        <p class="lead">
          Role para estudar do Capítulo 1 ao 5, simulado, flashcards e referências.
          Use o menu à esquerda para pular com âncoras (<code>#capitulo-1</code>, <code>#simulado</code>…).
        </p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#capitulo-1" data-anchor>Começar capítulo 1</a>
          <a class="btn btn-ghost" href="#simulado" data-anchor>Ir ao simulado</a>
        </div>
        <div class="hero-stats">
          <div class="hero-stat"><strong>5</strong><span>Capítulos</span></div>
          <div class="hero-stat"><strong>30</strong><span>Questões</span></div>
          <div class="hero-stat"><strong>1</strong><span>Página</span></div>
        </div>
      </section>"""


def build_index_body(sources: dict[str, str] | None = None) -> str:
    parts = [hero_block()]
    for section_id, source_file, kicker in SECTION_SOURCES:
        inner = (sources or {}).get(source_file) or extract_panel_html(source_file)
        parts.append(wrap_section(section_id, kicker, inner))
    return "\n".join(parts)


def build_index_html(sources: dict[str, str] | None = None) -> str:
    body = build_index_body(sources)
    nav = static_nav()
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="Curso contínuo CTN arts. 96 a 112 — Legislação Tributária FGV">
  <meta name="theme-color" content="#0a0e17">
  <title>CTN arts. 96–112 | Estudo completo</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONT_URL}" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
</head>
<body class="premium-site single-page">
  <a class="skip-link" href="#conteudo-principal">Ir ao conteúdo</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="#inicio" data-anchor>
        <span class="brand-badge" aria-hidden="true">§</span>
        <div>
          <p class="brand-kicker">Academia Tributária</p>
          <p class="brand-title">CTN · arts. 96 a 112</p>
        </div>
      </a>
      <div class="header-actions">
        <a class="btn btn-primary btn-sm header-cta" href="#simulado" data-anchor>Simulado</a>
        <button type="button" class="btn btn-icon" id="theme-toggle" aria-pressed="false" aria-label="Alternar tema claro">
          <span class="theme-icon" aria-hidden="true">☀</span>
        </button>
        <button type="button" class="btn btn-ghost nav-toggle" id="nav-toggle" aria-expanded="false" aria-controls="sidebar">Menu</button>
      </div>
    </div>
  </header>
  <div class="layout">
    <aside class="sidebar" id="sidebar" aria-label="Navegação por seções">
      <p class="sidebar-label">Sumário</p>
      <nav>
      {nav}
      </nav>
    </aside>
    <main class="main" id="conteudo-principal" tabindex="-1">
{body}
    </main>
  </div>
{footer_html()}
  <script type="module" src="js/site-ui.js"></script>
  <script type="module">
import {{ initQuizPage }} from './js/quiz-page.js';
import {{ initFlashcards }} from './js/flashcards.js';
initQuizPage();
initFlashcards();
  </script>
</body>
</html>"""


def generate_all() -> None:
    index_path = ROOT / "index.html"
    snapshot: dict[str, str] = {}
    for _, src, _ in SECTION_SOURCES:
        if (ROOT / src).is_file():
            snapshot[src] = extract_panel_html(src)
        elif index_path.is_file() and not snapshot:
            pass
    if not snapshot and index_path.is_file():
        snapshot = extract_sections_from_index(index_path.read_text(encoding="utf-8"))

    index_path.write_text(build_index_html(snapshot), encoding="utf-8")
    print("Gerado: index.html")

    for name in LEGACY_REMOVE:
        p = ROOT / name
        if p.is_file():
            p.unlink()
            print("Removido:", name)


def extract_sections_from_index(html: str) -> dict[str, str]:
    """Reconstrói fontes a partir de index.html já gerado (rebuild sem capitulo-*.html)."""
    out: dict[str, str] = {}
    for section_id, source_file, _ in SECTION_SOURCES:
        pat = rf'<section id="{section_id}"[^>]*>.*?<p class="section-kicker">[^<]*</p>\s*(.*?)\s*</section>'
        m = re.search(pat, html, re.DOTALL)
        if m:
            out[source_file] = m.group(1).strip()
    return out


if __name__ == "__main__":
    if not any((ROOT / s[1]).is_file() for s in SECTION_SOURCES):
        print("Aviso: arquivos capitulo-*.html ausentes; rode após restaurar ou edite index manualmente.")
    generate_all()