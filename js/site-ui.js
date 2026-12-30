/** Tema, menu mobile, âncoras e destaque da seção visível. */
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

  document.querySelectorAll("[data-anchor], .site-nav a, .footer-links a[href^='#']").forEach((link) => {
    link.addEventListener("click", () => {
      if (window.matchMedia("(max-width: 959px)").matches) {
        sidebar?.classList.remove("is-open");
        toggle?.setAttribute("aria-expanded", "false");
      }
    });
  });
}

function initScrollSpy() {
  const navLinks = document.querySelectorAll(".site-nav a[href^='#']");
  const sections = [...navLinks]
    .map((a) => document.querySelector(a.getAttribute("href")))
    .filter(Boolean);

  if (!sections.length) return;

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const id = entry.target.id;
        navLinks.forEach((a) => {
          a.classList.toggle("is-active", a.getAttribute("href") === `#${id}`);
        });
      });
    },
    { rootMargin: "-30% 0px -55% 0px", threshold: 0 }
  );

  sections.forEach((sec) => observer.observe(sec));
}

function initSimuladoRefresh() {
  const fire = () => window.dispatchEvent(new CustomEvent("quiz-refresh"));
  document.querySelectorAll('a[href="#simulado"], .header-cta[href="#simulado"]').forEach((link) => {
    link.addEventListener("click", () => {
      setTimeout(fire, 80);
    });
  });
}

function initQuizJumpLinks() {
  document.querySelectorAll("[data-quiz-jump]").forEach((el) => {
    el.addEventListener("click", () => {
      const cap = el.getAttribute("data-quiz-jump");
      if (cap) {
        requestAnimationFrame(() => {
          document.querySelector(`[data-cap="${cap}"]`)?.click();
        });
      }
    });
  });
}

initTheme();
initMobileNav();
initScrollSpy();
initSimuladoRefresh();
initQuizJumpLinks();