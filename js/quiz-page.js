import { renderQuiz } from "./quiz-engine.js";

const params = new URLSearchParams(window.location.search);
const capFilter = params.get("cap");

export async function initQuizPage() {
  const res = await fetch(new URL("../data/quiz.json", import.meta.url));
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
    history.replaceState(null, "", `#${cap}`);
  });

  if (window.location.hash) {
    const cap = window.location.hash.slice(1);
    const btn = tabs.querySelector(`[data-cap="${cap}"]`);
    btn?.click();
  }
}

initQuizPage();