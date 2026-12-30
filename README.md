# Estudo interativo — CTN arts. 96 a 112 (FGV / Receita Federal)

Site estático com capítulos, simulado de 30 questões, flashcards e referências oficiais.

## Publicação (GitHub Pages)

Branch `main`, raiz do repositório. Cada rota é um **arquivo HTML físico** (ex.: `capitulo-1.html`, `simulado.html`).

## Regenerar páginas

```bash
python scripts/build_pages.py
```

Extrai o corpo das fontes legadas em `capitulos/` (se existirem) ou edite o conteúdo em `build_pages.py` / arquivos gerados.

## Desenvolvimento local

Use um servidor estático local para o simulado (`data/quiz.json`). As páginas de capítulo funcionam sem JavaScript.

## Fonte

Apostila *Direito Tributário & Legislação Tributária* — arts. 96 a 112 do CTN (preparação FGV · Analista-Tributário RFB 2027).