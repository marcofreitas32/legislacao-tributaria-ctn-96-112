# -*- coding: utf-8 -*-
"""Gera páginas HTML estáticas do curso (execução local)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def shell(depth: int, title: str, breadcrumb: list, body: str, extra_script: str = "") -> str:
    prefix = "../" * depth
    parts = []
    for i, b in enumerate(breadcrumb):
        if i < len(breadcrumb) - 1:
            parts.append(f'<a href="{prefix}{b["href"]}">{b["label"]}</a>')
            parts.append('<span class="bc-sep" aria-hidden="true">›</span>')
        else:
            parts.append(f'<span aria-current="page">{b["label"]}</span>')
    bc_html = " ".join(parts)

    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="{title} — CTN arts. 96 a 112">
  <title>{title}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,600;0,9..40,700&family=Fraunces:opsz,wght@9..144,600;9..144,700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}css/styles.css">
</head>
<body>
  <a class="skip-link" href="#conteudo-principal">Ir ao conteúdo</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="brand" data-home-link href="{prefix}index.html">
        <span class="brand-badge" aria-hidden="true">§</span>
        <div>
          <p class="brand-kicker">Estudo interativo</p>
          <h1 class="brand-title">CTN · arts. 96 a 112</h1>
        </div>
      </a>
      <div class="header-actions">
        <button type="button" class="btn btn-ghost" id="theme-toggle" aria-pressed="false" aria-label="Alternar tema">◐</button>
        <button type="button" class="btn btn-ghost nav-toggle" id="nav-toggle" aria-expanded="false" aria-controls="sidebar">Menu</button>
      </div>
    </div>
  </header>
  <div class="layout">
    <aside class="sidebar" id="sidebar" aria-label="Navegação do site">
      <nav><ul class="site-nav" id="site-nav-list"></ul></nav>
    </aside>
    <main class="main" id="conteudo-principal" tabindex="-1">
      <nav class="breadcrumb" id="breadcrumb" aria-label="Você está em">{bc_html}</nav>
      {body}
    </main>
  </div>
  <footer class="site-footer"><p>Material educacional · não substitui orientação profissional · Base: apostila FGV (CTN 96–112)</p></footer>
  <script type="module">
    import {{ mountLayout }} from "{prefix}js/layout.js";
    mountLayout({{ depth: {depth}, pageTitle: {title!r}, breadcrumb: {breadcrumb!r} }});
    {extra_script}
  </script>
</body>
</html>"""


def write(rel_path: str, html: str) -> None:
    p = ROOT / rel_path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")


if __name__ == "__main__":
    print("Run from agent with page definitions")