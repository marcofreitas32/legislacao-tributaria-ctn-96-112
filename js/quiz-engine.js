function shuffleInPlace(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

/** Embaralha perguntas e alternativas; remapeia correctIndex. Não altera o JSON. */
export function shuffleQuizQuestions(questions) {
  const shuffledQs = shuffleInPlace([...questions]);
  return shuffledQs.map((q) => {
    const tagged = q.options.map((text, originalIndex) => ({ text, originalIndex }));
    shuffleInPlace(tagged);
    return {
      ...q,
      options: tagged.map((t) => t.text),
      correctIndex: tagged.findIndex((t) => t.originalIndex === q.correctIndex),
    };
  });
}

export function renderQuiz(root, questions, subtitle) {
  if (!questions.length) {
    root.innerHTML = "<p class=\"muted\">Nenhuma questão neste filtro.</p>";
    return;
  }

  const displayQuestions = shuffleQuizQuestions(questions);

  root.innerHTML = `
    <p class="quiz-intro muted">${subtitle} · ${questions.length} questão(ões) · ordem embaralhada a cada carregamento · gabarito conforme apostila</p>
    <form class="quiz-form" novalidate>
      ${displayQuestions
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
      <div class="quiz-verdict" data-verdict hidden aria-live="polite" aria-atomic="true">
        <p class="quiz-score-line" data-score></p>
        <p class="quiz-pct" data-pct></p>
        <p class="quiz-result" data-result></p>
        <p class="quiz-criterion muted">Critério FGV: aprovação com 70% ou mais de acertos.</p>
      </div>
    </form>
  `;

  const form = root.querySelector(".quiz-form");
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    let ok = 0;
    displayQuestions.forEach((q) => {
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
    const total = displayQuestions.length;
    const pct = total ? Math.round((ok / total) * 100) : 0;
    const passed = pct >= 70;
    const verdict = form.querySelector("[data-verdict]");
    verdict.hidden = false;
    verdict.classList.toggle("is-pass", passed);
    verdict.classList.toggle("is-fail", !passed);
    form.querySelector("[data-score]").textContent = `Pontuação: ${ok} de ${total} acertos`;
    form.querySelector("[data-pct]").textContent = `Desempenho: ${pct}%`;
    form.querySelector("[data-result]").textContent = passed
      ? "Resultado: APROVADO"
      : "Resultado: REPROVADO";
    verdict.scrollIntoView({ behavior: "smooth", block: "nearest" });
  });

  form.querySelector("[data-reset]").addEventListener("click", () => {
    renderQuiz(root, questions, subtitle);
  });
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}