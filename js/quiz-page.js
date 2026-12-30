import { renderQuiz, sampleQuestionsForSession } from "./quiz-engine.js";

const params = new URLSearchParams(window.location.search);
const capFilter = params.get("cap");

let quizRuntime = null;

function getActiveCap(tabs) {
  return tabs?.querySelector(".tab-btn.is-active")?.dataset.cap || "cap1";
}

function drawRound(cap) {
  if (!quizRuntime) return;
  const { data, chapters, root, tabs, perRound } = quizRuntime;
  const pool = data.questions.filter((q) => q.chapter === cap);
  const sampled = sampleQuestionsForSession(pool, perRound, cap);
  const title = `${chapters.find((x) => x.id === cap)?.title || cap} · banco: ${pool.length} questões`;
  renderQuiz(root, sampled, title, () => drawRound(cap));
  tabs?.querySelectorAll(".tab-btn").forEach((b) => {
    b.classList.toggle("is-active", b.dataset.cap === cap);
  });
}

export async function initQuizPage() {
  const res = await fetch("data/quiz.json", { cache: "no-store" });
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

  const startCap = capFilter || "cap1";
  drawRound(startCap);

  tabs.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-cap]");
    if (!btn) return;
    drawRound(btn.dataset.cap);
    history.replaceState(null, "", `#simulado`);
  });

  window.addEventListener("quiz-refresh", () => {
    drawRound(getActiveCap(tabs));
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