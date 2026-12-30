import { renderQuiz } from "./quiz-engine.js";

const params = new URLSearchParams(window.location.search);
const capFilter = params.get("cap");

export async function initQuizPage() {
  const res = await fetch("data/quiz.json", { cache: "no-store" });
  const data = await res.json();
  let questions = data.questions;
  if (capFilter) {
    questions = questions.filter((q) => q.chapter === capFilter);
  }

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

  const activeCap = capFilter || "cap1";
  const activeQs = data.questions.filter((q) => q.chapter === activeCap);
  renderQuiz(root, activeQs, `Capítulo — ${chapters.find((x) => x.id === activeCap)?.title || ""}`);

  tabs.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-cap]");
    if (!btn) return;
    tabs.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("is-active"));
    btn.classList.add("is-active");
    const cap = btn.dataset.cap;
    const qs = data.questions.filter((q) => q.chapter === cap);
    const title = chapters.find((x) => x.id === cap)?.title || "";
    renderQuiz(root, qs, title);
    history.replaceState(null, "", `#simulado`);
  });

  const hash = window.location.hash.slice(1);
  if (hash && hash.startsWith("cap")) {
    tabs.querySelector(`[data-cap="${hash}"]`)?.click();
  }
}

document.addEventListener("click", (e) => {
  const jump = e.target.closest("[data-quiz-jump]");
  if (!jump) return;
  const cap = jump.getAttribute("data-quiz-jump");
  document.querySelector(`[data-cap="${cap}"]`)?.click();
});