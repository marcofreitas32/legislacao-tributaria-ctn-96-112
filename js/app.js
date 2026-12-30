import { initNavigation, updateProgress } from "./navigation.js";
import { initQuiz, loadQuizFromData } from "./quiz.js";
import { loadContent, CONTENT_STATUS } from "./content-loader.js";

const THEME_KEY = "estudo-tributario-theme";

function initTheme() {
  const btn = document.getElementById("theme-toggle");
  const stored = localStorage.getItem(THEME_KEY);
  if (stored === "dark") {
    document.documentElement.setAttribute("data-theme", "dark");
    btn?.setAttribute("aria-pressed", "true");
  }
  btn?.addEventListener("click", () => {
    const isDark = document.documentElement.getAttribute("data-theme") === "dark";
    if (isDark) {
      document.documentElement.removeAttribute("data-theme");
      localStorage.setItem(THEME_KEY, "light");
      btn.setAttribute("aria-pressed", "false");
    } else {
      document.documentElement.setAttribute("data-theme", "dark");
      localStorage.setItem(THEME_KEY, "dark");
      btn.setAttribute("aria-pressed", "true");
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
  document.querySelectorAll(".toc-list a").forEach((link) => {
    link.addEventListener("click", () => {
      if (window.matchMedia("(max-width: 959px)").matches) {
        sidebar?.classList.remove("is-open");
        toggle?.setAttribute("aria-expanded", "false");
      }
    });
  });
}

function renderFlashcards(cards) {
  const deck = document.getElementById("flashcard-deck");
  if (!deck) return;
  if (!cards?.length) return;

  deck.innerHTML = cards
    .map(
      (c, i) => `
    <div class="flashcard" data-index="${i}" tabindex="0" role="button" aria-label="Cartão: ${escapeAttr(c.front)}">
      <div class="flashcard-inner">
        <div class="flashcard-face flashcard-front">${escapeHtml(c.front)}</div>
        <div class="flashcard-face flashcard-back">${escapeHtml(c.back)}</div>
      </div>
    </div>`
    )
    .join("");

  deck.querySelectorAll(".flashcard").forEach((card) => {
    const flip = () => card.classList.toggle("is-flipped");
    card.addEventListener("click", flip);
    card.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        flip();
      }
    });
  });
}

function renderGlossary(terms) {
  const root = document.getElementById("glossary-root");
  if (!root || !terms?.length) return;
  root.innerHTML = terms
    .map((t) => `<dt>${escapeHtml(t.term)}</dt><dd>${escapeHtml(t.definition)}</dd>`)
    .join("");
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function escapeAttr(str) {
  return escapeHtml(str).replace(/'/g, "&#39;");
}

function setContentStatus(text) {
  const el = document.getElementById("content-status");
  if (el) el.textContent = text;
}

async function bootstrap() {
  initTheme();
  initMobileNav();
  initQuiz();
  initNavigation();

  const data = await loadContent();
  setContentStatus(CONTENT_STATUS.label);

  if (data?.sections?.length) {
    document.getElementById("sec-conteudo")?.removeAttribute("hidden");
  }

  if (data?.quiz?.length) {
    loadQuizFromData(data.quiz);
  }

  renderFlashcards(data?.flashcards);
  renderGlossary(data?.glossary);

  updateProgress();
}

bootstrap().catch((err) => {
  console.error(err);
  setContentStatus("Erro ao carregar dados");
});