let quizData = [];

const PLACEHOLDER_QUIZ = [
  {
    id: "demo-1",
    question: "Qual diploma consolidou o sistema tributário nacional brasileiro?",
    options: [
      "Código Civil de 2002",
      "Código Tributário Nacional (Lei 5.172/1966)",
      "Lei de Introdução às Normas do Direito Brasileiro",
      "Constituição de 1988 apenas",
    ],
    correctIndex: 1,
    explanation:
      "O CTN (Lei 5.172/1966) disciplina normas gerais de direito tributário; a CF/88 define competências e limites.",
  },
  {
    id: "demo-2",
    question: "Tributo é definido no CTN como toda prestação pecuniária compulsória, em moeda...",
    options: [
      "Voluntária, instituída por contrato",
      "Compulsória, instituída por lei",
      "Facultativa, instituída por decreto",
      "Compulsória, instituída apenas por lei complementar",
    ],
    correctIndex: 1,
    explanation: "Art. 3º do CTN: prestação pecuniária compulsória, em moeda, que não constitua sanção por ato ilícito.",
  },
];

export function loadQuizFromData(questions) {
  quizData = questions;
  renderQuiz();
}

export function initQuiz() {
  if (!quizData.length) {
    quizData = PLACEHOLDER_QUIZ;
  }
  renderQuiz();
}

function renderQuiz() {
  const root = document.getElementById("quiz-root");
  if (!root) return;

  const isPlaceholder = quizData === PLACEHOLDER_QUIZ;

  root.innerHTML = `
    <p class="quiz-intro muted">${
      isPlaceholder
        ? "Questões de demonstração. Após o PDF, o quiz será gerado com base na apostila."
        : `${quizData.length} questão(ões) com base no material estudado.`
    }</p>
    <form id="quiz-form" novalidate>
      ${quizData
        .map(
          (q, qi) => `
        <fieldset class="quiz-question" data-q-index="${qi}">
          <legend>${qi + 1}. ${escapeHtml(q.question)}</legend>
          <div class="quiz-options">
            ${q.options
              .map(
                (opt, oi) => `
              <label>
                <input type="radio" name="q${qi}" value="${oi}" required>
                <span>${escapeHtml(opt)}</span>
              </label>`
              )
              .join("")}
          </div>
          <div class="quiz-feedback" role="status" aria-live="polite"></div>
        </fieldset>`
        )
        .join("")}
      <div class="quiz-actions">
        <button type="submit" class="btn">Corrigir</button>
        <button type="button" class="btn btn-ghost" id="quiz-reset">Refazer</button>
      </div>
      <p class="quiz-score" id="quiz-score" hidden></p>
    </form>
  `;

  const form = document.getElementById("quiz-form");
  form?.addEventListener("submit", (e) => {
    e.preventDefault();
    gradeQuiz();
  });
  document.getElementById("quiz-reset")?.addEventListener("click", () => {
    form?.reset();
    document.querySelectorAll(".quiz-feedback").forEach((f) => {
      f.classList.remove("is-visible", "ok", "err");
      f.textContent = "";
    });
    const scoreEl = document.getElementById("quiz-score");
    if (scoreEl) scoreEl.hidden = true;
  });
}

function gradeQuiz() {
  let correct = 0;
  quizData.forEach((q, qi) => {
    const field = document.querySelector(`[data-q-index="${qi}"]`);
    const selected = field?.querySelector(`input[name="q${qi}"]:checked`);
    const feedback = field?.querySelector(".quiz-feedback");
    if (!feedback) return;

    if (!selected) {
      feedback.textContent = "Selecione uma alternativa.";
      feedback.className = "quiz-feedback is-visible err";
      return;
    }

    const idx = Number(selected.value);
    if (idx === q.correctIndex) {
      correct++;
      feedback.textContent = q.explanation || "Correto!";
      feedback.className = "quiz-feedback is-visible ok";
    } else {
      feedback.textContent = q.explanation || "Revise o tópico correspondente na apostila.";
      feedback.className = "quiz-feedback is-visible err";
    }
  });

  const scoreEl = document.getElementById("quiz-score");
  if (scoreEl) {
    scoreEl.hidden = false;
    scoreEl.textContent = `Pontuação: ${correct} de ${quizData.length}`;
  }
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}