export function renderQuiz(root, questions, subtitle) {
  if (!questions.length) {
    root.innerHTML = "<p class=\"muted\">Nenhuma questão neste filtro.</p>";
    return;
  }

  root.innerHTML = `
    <p class="quiz-intro muted">${subtitle} · ${questions.length} questão(ões) · Gabarito conforme apostila</p>
    <form class="quiz-form" novalidate>
      ${questions
        .map(
          (q, qi) => `
        <fieldset class="quiz-question" data-qid="${q.id}">
          <legend><span class="q-num">Q${q.id}</span> ${escapeHtml(q.question)}</legend>
          <div class="quiz-options">
            ${q.options
              .map(
                (opt, oi) => `
              <label>
                <input type="radio" name="q${q.id}" value="${oi}" required>
                <span><strong>${String.fromCharCode(65 + oi)}.</strong> ${escapeHtml(opt)}</span>
              </label>`
              )
              .join("")}
          </div>
          <div class="quiz-feedback" role="status"></div>
        </fieldset>`
        )
        .join("")}
      <div class="quiz-actions">
        <button type="submit" class="btn">Corrigir</button>
        <button type="button" class="btn btn-ghost" data-reset>Refazer</button>
      </div>
      <p class="quiz-score" data-score hidden></p>
    </form>
  `;

  const form = root.querySelector(".quiz-form");
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    let ok = 0;
    questions.forEach((q) => {
      const field = form.querySelector(`[data-qid="${q.id}"]`);
      const selected = field.querySelector(`input[name="q${q.id}"]:checked`);
      const fb = field.querySelector(".quiz-feedback");
      if (!selected) {
        fb.textContent = "Marque uma alternativa.";
        fb.className = "quiz-feedback is-visible err";
        return;
      }
      const idx = Number(selected.value);
      if (idx === q.correctIndex) {
        ok++;
        fb.textContent = q.explanation || "Correto.";
        fb.className = "quiz-feedback is-visible ok";
      } else {
        fb.textContent =
          (q.explanation || "") +
          ` Alternativa correta: ${String.fromCharCode(65 + q.correctIndex)}.`;
        fb.className = "quiz-feedback is-visible err";
      }
    });
    const score = form.querySelector("[data-score]");
    score.hidden = false;
    score.textContent = `Acertos: ${ok} de ${questions.length}`;
  });

  form.querySelector("[data-reset]").addEventListener("click", () => {
    form.reset();
    form.querySelectorAll(".quiz-feedback").forEach((f) => {
      f.classList.remove("is-visible", "ok", "err");
      f.textContent = "";
    });
    form.querySelector("[data-score]").hidden = true;
  });
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}