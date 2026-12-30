import { renderQuiz, sampleQuestionsForSession } from "./quiz-engine.js";

const params = new URLSearchParams(window.location.search);
const capFilter = params.get("cap");

let quizRuntime = null;
let initPromise = null;
let tabsBound = false;

function getActiveCap(tabs) {
  return tabs?.querySelector(".tab-btn.is-active")?.dataset.cap || "cap1";
}

function drawRound(cap, reason = "draw") {
  if (!quizRuntime) {
    return false;
  }
  const { data, chapters, root, tabs, perRound } = quizRuntime;
  const pool = data.questions.filter((q) => q.chapter === cap);
  const sampled = sampleQuestionsForSession(pool, perRound, cap, { avoidLast: true });
  const ids = sampled.map((q) => q.id).join(", ");
  const title = `${chapters.find((x) => x.id === cap)?.title || cap} · banco: ${pool.length} · rodada (${reason})`;
  renderQuiz(root, sampled, title, () => drawRound(cap, "refazer"), ids);
  tabs?.querySelectorAll(".tab-btn").forEach((b) => {
    b.classList.toggle("is-active", b.dataset.cap === cap);
  });
  return true;
}

function bindTabs(tabs) {
  if (tabsBound || !tabs) return;
  tabsBound = true;
  tabs.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-cap]");
    if (!btn) return;
    drawRound(btn.dataset.cap, "aba");
    history.replaceState(null, "", `#simulado`);
  });
}

export function initQuizPage() {
  if (initPromise) return initPromise;

  initPromise = (async () => {
    const cacheBust = Date.now();
    const res = await fetch(`data/quiz.json?_=${cacheBust}`, { cache: "no-store" });
    if (!res.ok) throw new Error(`quiz.json HTTP ${res.status}`);
    const data = await res.json();
    const perRound = data.meta?.questionsPerRound ?? 6;

    const tabs = document.getElementById("quiz-tabs");
    const root = document.getElementById("quiz-app");
    if (!tabs || !root) return;

    const chapters = data.chapters;
    tabs.innerHTML = chapters
      .map(
        (c) =>
          `<button type="button" class="tab-btn${capFilter === c.id || (!capFilter && c.id === "cap1") ? " is-active" : ""}" data-cap="${c.id}">${c.title}</button>`
      )
      .join("");

    quizRuntime = { data, chapters, root, tabs, perRound };
    bindTabs(tabs);

    const startCap = capFilter || "cap1";
    drawRound(startCap, "inicio");

    const hash = window.location.hash.slice(1);
    if (hash && hash.startsWith("cap")) {
      const btn = tabs.querySelector(`[data-cap="${hash}"]`);
      if (btn && btn.dataset.cap !== startCap) {
        drawRound(btn.dataset.cap, "hash");
      }
    }
  })();

  return initPromise;
}

window.addEventListener("quiz-refresh", () => {
  initPromise?.then(() => {
    if (!quizRuntime) return;
    drawRound(getActiveCap(quizRuntime.tabs), "menu-simulado");
  });
});

document.addEventListener("click", (e) => {
  const jump = e.target.closest("[data-quiz-jump]");
  if (!jump) return;
  e.preventDefault();
  const cap = jump.getAttribute("data-quiz-jump");
  initPromise?.then(() => {
    drawRound(cap, "link-capitulo");
    quizRuntime?.tabs.querySelector(`[data-cap="${cap}"]`)?.classList.add("is-active");
    history.replaceState(null, "", `#simulado`);
  });
});