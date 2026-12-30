/** Navegação hierárquica compartilhada (GitHub Pages, site estático). */
export const SITE = {
  title: "CTN arts. 96–112",
  subtitle: "Legislação Tributária · FGV · Receita Federal",
  base: "", // raiz do repositório
};

export const NAV = [
  { href: "index.html", label: "Início", icon: "⌂" },
  {
    label: "Capítulos",
    children: [
      { href: "capitulos/01-fontes.html", label: "1. Fontes (arts. 96–100)" },
      { href: "capitulos/02-vigencia.html", label: "2. Vigência (arts. 101–104)" },
      { href: "capitulos/03-aplicacao.html", label: "3. Aplicação (arts. 105–106)" },
      { href: "capitulos/04-interpretacao.html", label: "4. Interpretação (107, 109–112)" },
      { href: "capitulos/05-integracao.html", label: "5. Integração (art. 108)" },
    ],
  },
  {
    label: "Prática",
    children: [
      { href: "questoes/index.html", label: "Simulados FGV (30 questões)" },
      { href: "recursos/flashcards.html", label: "Flashcards" },
      { href: "recursos/exercicios.html", label: "Exercícios guiados" },
    ],
  },
  {
    label: "Referências",
    children: [
      { href: "recursos/sintese.html", label: "Quadro-síntese" },
      { href: "recursos/glossario.html", label: "Glossário" },
      { href: "recursos/fontes.html", label: "Fontes oficiais" },
    ],
  },
];

function rel(path, depth) {
  if (!depth) return path;
  return `${"../".repeat(depth)}${path}`;
}

function renderNavItems(items, depth, currentPath) {
  return items
    .map((item) => {
      if (item.children) {
        return `<li class="nav-group"><span class="nav-group-label">${item.label}</span><ul>${renderNavItems(
          item.children,
          depth,
          currentPath
        )}</ul></li>`;
      }
      const href = rel(item.href, depth);
      const active = currentPath.endsWith(item.href) || (item.href === "index.html" && /\/index\.html$/.test(currentPath) && !currentPath.includes("/capitulos/") && !currentPath.includes("/questoes/") && !currentPath.includes("/recursos/"));
      const isHome = item.href === "index.html" && !currentPath.includes("/capitulos/") && !currentPath.includes("/questoes/") && !currentPath.includes("/recursos/") && (currentPath.endsWith("/index.html") || currentPath.endsWith("/"));
      const cls = active || (item.href === "index.html" && isHome) ? ' class="is-active"' : "";
      return `<li><a href="${href}"${cls}>${item.icon ? `<span aria-hidden="true">${item.icon}</span> ` : ""}${item.label}</a></li>`;
    })
    .join("");
}

export function mountLayout({ depth = 0, pageTitle, breadcrumb = [] } = {}) {
  const prefix = depth ? "../".repeat(depth) : "";
  document.title = `${pageTitle} | ${SITE.title}`;

  const header = document.querySelector("[data-site-header]");
  if (header) {
    header.innerHTML = `
      <a class="skip-link" href="#conteudo-principal">Ir ao conteúdo</motion>
    `;
  }

  const bc = document.getElementById("breadcrumb");
  if (bc && breadcrumb.length) {
    bc.innerHTML = breadcrumb
      .map((b, i) =>
        i === breadcrumb.length - 1
          ? `<span aria-current="page">${b.label}</span>`
          : `<a href="${rel(b.href, depth)}">${b.label}</a>`
      )
      .join(' <span class="bc-sep" aria-hidden="true">›</span> ');
  }

  const toc = document.getElementById("site-nav-list");
  if (toc) {
    const current = window.location.pathname.replace(/\\/g, "/");
    toc.innerHTML = renderNavItems(NAV, depth, current);
  }

  document.querySelectorAll("[data-base]").forEach((el) => {
    const attr = el.getAttribute("href") || el.getAttribute("src");
    if (attr && !attr.startsWith("http")) {
      if (el.hasAttribute("href")) el.setAttribute("href", rel(attr, depth));
      if (el.hasAttribute("src")) el.setAttribute("src", rel(attr, depth));
    }
  });

  const home = document.querySelector("[data-home-link]");
  if (home) home.setAttribute("href", rel("index.html", depth));

  const themeBtn = document.getElementById("theme-toggle");
  const stored = localStorage.getItem("estudo-tributario-theme");
  if (stored === "dark") {
    document.documentElement.setAttribute("data-theme", "dark");
    themeBtn?.setAttribute("aria-pressed", "true");
  }
  themeBtn?.addEventListener("click", () => {
    const isDark = document.documentElement.getAttribute("data-theme") === "dark";
    if (isDark) {
      document.documentElement.removeAttribute("data-theme");
      localStorage.setItem("estudo-tributario-theme", "light");
      themeBtn.setAttribute("aria-pressed", "false");
    } else {
      document.documentElement.setAttribute("data-theme", "dark");
      localStorage.setItem("estudo-tributario-theme", "dark");
      themeBtn.setAttribute("aria-pressed", "true");
    }
  });

  const navToggle = document.getElementById("nav-toggle");
  const sidebar = document.getElementById("sidebar");
  navToggle?.addEventListener("click", () => {
    const open = sidebar?.classList.toggle("is-open");
    navToggle.setAttribute("aria-expanded", open ? "true" : "false");
  });
}