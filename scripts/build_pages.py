# -*- coding: utf-8 -*-
"""Gera todas as páginas HTML estáticas do curso (conteúdo embutido, links reais)."""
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

# Estrutura de navegação — renderizada em HTML em cada página (sem depender de JS).
NAV = [
    ("Início", "index.html", None),
    ("Capítulos", None, [
        ("1. Fontes (96–100)", "capitulo-1.html"),
        ("2. Vigência (101–104)", "capitulo-2.html"),
        ("3. Aplicação (105–106)", "capitulo-3.html"),
        ("4. Interpretação (107, 109–112)", "capitulo-4.html"),
        ("5. Integração (108)", "capitulo-5.html"),
    ]),
    ("Prática", None, [
        ("Simulado FGV (30 questões)", "simulado.html"),
        ("Flashcards", "flashcards.html"),
        ("Exercícios guiados", "exercicios.html"),
    ]),
    ("Referências", None, [
        ("Quadro-síntese", "sintese.html"),
        ("Glossário", "glossario.html"),
        ("Fontes oficiais", "fontes.html"),
    ]),
]


def static_nav(current_href: str) -> str:
    parts = ['<ul class="site-nav" id="site-nav-list">']
    for label, href, children in NAV:
        if children:
            parts.append(f'<li class="nav-group"><span class="nav-group-label">{label}</span><ul>')
            for cl, ch in children:
                active = ' class="is-active"' if ch == current_href else ""
                parts.append(f'<li><a href="{ch}"{active}>{cl}</a></li>')
            parts.append("</ul></li>")
        else:
            active = ' class="is-active"' if href == current_href else ""
            icon = '<span aria-hidden="true">⌂ </span>' if href == "index.html" else ""
            parts.append(f'<li><a href="{href}"{active}>{icon}{label}</a></li>')
    parts.append("</ul>")
    return "\n      ".join(parts)


def breadcrumb_html(crumbs: list[tuple[str, str | None]]) -> str:
    out = []
    for label, href in crumbs:
        if href:
            out.append(f'<a href="{href}">{label}</a>')
            out.append('<span class="bc-sep" aria-hidden="true">›</span>')
        else:
            out.append(f'<span aria-current="page">{label}</span>')
    return " ".join(out)


def footer_html() -> str:
    return """
  <footer class="site-footer">
    <div class="footer-grid">
      <div class="footer-brand">
        <span class="brand-badge brand-badge--sm" aria-hidden="true">§</span>
        <p><strong>Legislação Tributária</strong> · CTN arts. 96 a 112</p>
        <p class="footer-muted">Páginas HTML estáticas · GitHub Pages · banca FGV</p>
      </div>
      <div>
        <p class="footer-heading">Estudar</p>
        <ul class="footer-links">
          <li><a href="capitulo-1.html">Capítulo 1</a></li>
          <li><a href="simulado.html">Simulado</a></li>
          <li><a href="sintese.html">Quadro-síntese</a></li>
        </ul>
      </div>
      <div>
        <p class="footer-heading">Referência</p>
        <ul class="footer-links">
          <li><a href="fontes.html">Fontes oficiais</a></li>
          <li><a href="https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm" target="_blank" rel="noopener">CTN Planalto</a></li>
          <li><a href="https://github.com/marcofreitas32/legislacao-tributaria-ctn-96-112" target="_blank" rel="noopener">Repositório</a></li>
        </ul>
      </div>
    </div>
    <p class="footer-bottom">© 2026 · Material educacional · Não substitui orientação jurídica.</p>
  </footer>"""


def page(
    *,
    filename: str,
    title: str,
    description: str,
    breadcrumbs: list[tuple[str, str | None]],
    body: str,
    extra_script: str = "",
) -> str:
    bc = breadcrumb_html(breadcrumbs)
    nav = static_nav(filename)
    script_block = f"""
  <script type="module" src="js/site-ui.js"></script>"""
    if extra_script:
        script_block += f"""
  <script type="module">
{extra_script}
  </script>"""

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#0a0e17">
  <title>{title} | CTN arts. 96–112</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONT_URL}" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
</head>
<body class="premium-site">
  <a class="skip-link" href="#conteudo-principal">Ir ao conteúdo</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" href="index.html">
        <span class="brand-badge" aria-hidden="true">§</span>
        <div>
          <p class="brand-kicker">Academia Tributária</p>
          <p class="brand-title">CTN · arts. 96 a 112</p>
        </div>
      </a>
      <div class="header-actions">
        <a class="btn btn-primary btn-sm header-cta" href="simulado.html">Simulado</a>
        <button type="button" class="btn btn-icon" id="theme-toggle" aria-pressed="false" aria-label="Alternar tema claro">
          <span class="theme-icon" aria-hidden="true">☀</span>
        </button>
        <button type="button" class="btn btn-ghost nav-toggle" id="nav-toggle" aria-expanded="false" aria-controls="sidebar">Menu</button>
      </div>
    </div>
  </header>
  <div class="layout">
    <aside class="sidebar" id="sidebar" aria-label="Navegação do site">
      <p class="sidebar-label">Trilha do curso</p>
      <nav>
      {nav}
      </nav>
    </aside>
    <main class="main" id="conteudo-principal" tabindex="-1">
      <nav class="breadcrumb" aria-label="Você está em">{bc}</nav>
{body}
    </main>
  </div>
{footer_html()}
{script_block}
</body>
</html>"""


def write(rel: str, html: str) -> None:
    (ROOT / rel).write_text(html, encoding="utf-8")


def extract_panel_body(source_rel: str, fallback_rel: str | None = None) -> str:
    path = ROOT / source_rel
    if not path.is_file() and fallback_rel:
        path = ROOT / fallback_rel
    text = path.read_text(encoding="utf-8")
    m = re.search(
        r'<nav class="breadcrumb"[^>]*>.*?</nav>\s*(.*?)\s*</main>',
        text,
        re.DOTALL,
    )
    if not m:
        raise ValueError(f"Corpo não encontrado em {source_rel}")
    body = m.group(1)
    body = body.replace("../questoes/index.html", "simulado.html")
    body = body.replace("questoes/index.html", "simulado.html")
    body = body.replace("../", "")
    return body.strip()


CHAPTER_META = [
    ("capitulo-1.html", "capitulos/01-fontes.html", "Capítulo 1 — Fontes", "CTN arts. 96 a 100 — fontes da legislação tributária"),
    ("capitulo-2.html", "capitulos/02-vigencia.html", "Capítulo 2 — Vigência", "CTN arts. 101 a 104 — vigência"),
    ("capitulo-3.html", "capitulos/03-aplicacao.html", "Capítulo 3 — Aplicação", "CTN arts. 105 e 106 — aplicação"),
    ("capitulo-4.html", "capitulos/04-interpretacao.html", "Capítulo 4 — Interpretação", "CTN arts. 107, 109 a 112"),
    ("capitulo-5.html", "capitulos/05-integracao.html", "Capítulo 5 — Integração", "CTN art. 108 — integração"),
]

RESOURCE_PAGES = [
    ("sintese.html", "recursos/sintese.html", "Quadro-síntese", "Tabela de revisão arts. 96–112"),
    ("glossario.html", "recursos/glossario.html", "Glossário", "Termos-chave do curso"),
    ("fontes.html", "recursos/fontes.html", "Fontes oficiais", "Links Planalto e legislação"),
    ("exercicios.html", "recursos/exercicios.html", "Exercícios guiados", "Roteiro FGV integrado"),
]

INDEX_BODY = """
      <section class="hero-premium">
        <span class="hero-badge">Receita Federal 2027 · FGV</span>
        <h2>Legislação Tributária no CTN</h2>
        <p class="lead">
          Curso em <strong>páginas HTML estáticas</strong>: cada capítulo é um arquivo com conteúdo completo,
          navegação por links e design premium (justiça · dourado · azul profundo).
        </p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="capitulo-1.html">Começar capítulo 1</a>
          <a class="btn btn-ghost" href="simulado.html">Simulado FGV</a>
        </div>
        <div class="hero-stats">
          <div class="hero-stat"><strong>5</strong><span>Capítulos</span></div>
          <div class="hero-stat"><strong>30</strong><span>Questões</span></div>
          <div class="hero-stat"><strong>96–112</strong><span>Arts. CTN</span></div>
        </div>
      </section>

      <section class="panel">
        <p class="section-kicker">Trilha</p>
        <h2>Capítulos do curso</h2>
        <div class="chapter-grid">
          <a class="chapter-card" href="capitulo-1.html"><h3>1 · Fontes</h3><p>Arts. 96–100 · Legalidade · Normas complementares</p><span class="card-meta">capitulo-1.html →</span></a>
          <a class="chapter-card" href="capitulo-2.html"><h3>2 · Vigência</h3><p>Arts. 101–104 · LINDB · Art. 104</p><span class="card-meta">capitulo-2.html →</span></a>
          <a class="chapter-card" href="capitulo-3.html"><h3>3 · Aplicação</h3><p>Arts. 105–106 · Retroatividade</p><span class="card-meta">capitulo-3.html →</span></a>
          <a class="chapter-card" href="capitulo-4.html"><h3>4 · Interpretação</h3><p>LC 236/2026 · Arts. 109–112</p><span class="card-meta">capitulo-4.html →</span></a>
          <a class="chapter-card" href="capitulo-5.html"><h3>5 · Integração</h3><p>Art. 108 · Ordem A-T-P-E</p><span class="card-meta">capitulo-5.html →</span></a>
        </div>
      </section>

      <section class="panel">
        <p class="section-kicker">Prática</p>
        <h2>Simulados e revisão</h2>
        <div class="chapter-grid">
          <a class="chapter-card" href="simulado.html"><h3>Simulado FGV</h3><p>30 questões com correção (JavaScript)</p><span class="card-meta">simulado.html →</span></a>
          <a class="chapter-card" href="flashcards.html"><h3>Flashcards</h3><p>Macetes L-T-D-N, P-J-A, A-T-P-E</p><span class="card-meta">flashcards.html →</span></a>
          <a class="chapter-card" href="sintese.html"><h3>Quadro-síntese</h3><p>Revisão relâmpago</p><span class="card-meta">sintese.html →</span></a>
        </div>
      </section>
"""

SIMULADO_BODY = """
<section class="panel">
  <p class="section-kicker">Prática</p>
  <h2>30 questões no estilo FGV</h2>
  <p class="lead">Gabarito da apostila · feedback ao clicar em Corrigir. Conteúdo das perguntas carregado de <code>data/quiz.json</code>.</p>
  <div class="tabs" id="quiz-tabs" role="tablist"></div>
  <div id="quiz-app"></div>
</section>
"""

FLASHCARDS_BODY = """
<section class="panel">
  <h2>Flashcards</h2>
  <p class="muted">Clique para virar · conteúdo fixo nesta página.</p>
  <div class="flashcard-deck" id="deck">
    <div class="flashcard" tabindex="0" role="button"><div class="flashcard-inner"><div class="flashcard-face flashcard-front">Art. 96 — legislação tributária?</div><div class="flashcard-face flashcard-back">Leis, Tratados, Decretos, Normas complementares (L-T-D-N)</div></div></div>
    <div class="flashcard" tabindex="0" role="button"><div class="flashcard-inner"><div class="flashcard-face flashcard-front">Art. 100, parágrafo único</div><div class="flashcard-face flashcard-back">Exclui P-J-A; tributo principal continua devido</div></div></div>
    <div class="flashcard" tabindex="0" role="button"><div class="flashcard-inner"><div class="flashcard-face flashcard-front">Art. 108 — ordem</div><div class="flashcard-face flashcard-back">Analogia → Princ. tributários → Princ. direito público → Equidade</div></div></div>
    <div class="flashcard" tabindex="0" role="button"><div class="flashcard-inner"><div class="flashcard-face flashcard-front">Art. 111 — literal</div><div class="flashcard-face flashcard-back">Suspensão, Exclusão, Isenção, Dispensa acessória (sem extinção/imunidade)</div></div></div>
  </div>
</section>
"""

FLASHCARDS_SCRIPT = """
document.querySelectorAll('.flashcard').forEach((el) => {
  const flip = () => el.classList.toggle('is-flipped');
  el.addEventListener('click', flip);
  el.addEventListener('keydown', (e) => {
    if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); flip(); }
  });
});
"""

QUIZ_SCRIPT = """
import { initQuizPage } from './js/quiz-page.js';
initQuizPage();
"""


def generate_all() -> list[str]:
    generated: list[str] = []

    write(
        "index.html",
        page(
            filename="index.html",
            title="Início",
            description="Curso interativo CTN arts. 96 a 112",
            breadcrumbs=[("Início", None)],
            body=INDEX_BODY,
        ),
    )
    generated.append("index.html")

    for fname, src, title, desc in CHAPTER_META:
        body = extract_panel_body(src, fname)
        nav_prev_next = _chapter_pager(fname)
        write(
            fname,
            page(
                filename=fname,
                title=title,
                description=desc,
                breadcrumbs=[("Início", "index.html"), (title, None)],
                body=body + nav_prev_next,
            ),
        )
        generated.append(fname)

    for fname, src, title, desc in RESOURCE_PAGES:
        body = extract_panel_body(src, fname)
        write(
            fname,
            page(
                filename=fname,
                title=title,
                description=desc,
                breadcrumbs=[("Início", "index.html"), (title, None)],
                body=body,
            ),
        )
        generated.append(fname)

    write(
        "simulado.html",
        page(
            filename="simulado.html",
            title="Simulado FGV",
            description="30 questões CTN 96-112",
            breadcrumbs=[("Início", "index.html"), ("Simulado", None)],
            body=SIMULADO_BODY,
            extra_script=QUIZ_SCRIPT.strip(),
        ),
    )
    generated.append("simulado.html")

    write(
        "flashcards.html",
        page(
            filename="flashcards.html",
            title="Flashcards",
            description="Cartões de revisão CTN",
            breadcrumbs=[("Início", "index.html"), ("Flashcards", None)],
            body=FLASHCARDS_BODY,
            extra_script=FLASHCARDS_SCRIPT.strip(),
        ),
    )
    generated.append("flashcards.html")

    return generated


def _chapter_pager(fname: str) -> str:
    order = [f"capitulo-{i}.html" for i in range(1, 6)]
    i = order.index(fname)
    prev_l = f'<a class="btn btn-ghost" href="{order[i-1]}">← Capítulo anterior</a>' if i else ""
    next_l = f'<a class="btn btn-primary" href="{order[i+1]}">Próximo capítulo →</a>' if i < 4 else ""
    return f'\n<nav class="chapter-pager" style="display:flex;flex-wrap:wrap;gap:0.75rem;margin-top:1.5rem">{prev_l}{next_l}</nav>'


if __name__ == "__main__":
    files = generate_all()
    print("Gerados:", len(files))
    for f in files:
        print(" ", f)