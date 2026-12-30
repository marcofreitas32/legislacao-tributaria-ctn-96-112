/** UI leve: tema claro/escuro e menu mobile (navegação é HTML estático). */
const THEME_KEY = "estudo-tributario-theme";

function initTheme() {
  const btn = document.getElementById("theme-toggle");
  const stored = localStorage.getItem(THEME_KEY);
  if (stored === "light") {
    document.documentElement.setAttribute("data-theme", "light");
    btn?.setAttribute("aria-pressed", "true");
    btn?.setAttribute("aria-label", "Alternar tema escuro");
  }
  btn?.addEventListener("click", () => {
    const isLight = document.documentElement.getAttribute("data-theme") === "light";
    if (isLight) {
      document.documentElement.removeAttribute("data-theme");
      localStorage.setItem(THEME_KEY, "dark");
      btn.setAttribute("aria-pressed", "false");
      btn.setAttribute("aria-label", "Alternar tema claro");
    } else {
      document.documentElement.setAttribute("data-theme", "light");
      localStorage.setItem(THEME_KEY, "light");
      btn.setAttribute("aria-pressed", "true");
      btn.setAttribute("aria-label", "Alternar tema escuro");
    }
  });
}

function initMobileNav() {
  const toggle = document.getElementById("nav-toggle");
  const sidebar = document.getElementById("sidebar");
  toggle?.addEventListener("click", () => {
    const open = sidebar?.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  });
}

initTheme();
initMobileNav();