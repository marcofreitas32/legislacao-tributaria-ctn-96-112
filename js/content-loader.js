import { attachReadCheckboxes } from "./navigation.js";

export const CONTENT_STATUS = {
  label: "Aguardando PDF",
};

function enrichmentHtml(blocks) {
  if (!blocks?.length) return "";
  return blocks
    .map(
      (b) => `
    <aside class="enrichment-box" data-source="${escapeAttr(b.source || "complemento")}">
      <h4>${escapeHtml(b.title)}</h4>
      <p>${escapeHtml(b.body)}</p>
      ${b.url ? `<p><a href="${escapeAttr(b.url)}" target="_blank" rel="noopener noreferrer">Fonte</a></p>` : ""}
    </aside>`
    )
    .join("");
}

export async function loadContent() {
  try {
    const res = await fetch("data/content.json", { cache: "no-store" });
    if (!res.ok) throw new Error("content.json not found");
    const data = await res.json();
    if (data.meta?.title) {
      document.querySelector(".brand-title")?.replaceChildren(document.createTextNode(data.meta.title));
      document.title = `Estudo Interativo | ${data.meta.title}`;
    }
    if (data.meta?.status) {
      CONTENT_STATUS.label = data.meta.status;
    }
    renderSections(data.sections || []);
    return data;
  } catch {
    CONTENT_STATUS.label = "Aguardando PDF";
    return { sections: [], quiz: [], flashcards: [], glossary: [] };
  }
}

function renderSections(sections) {
  const root = document.getElementById("sections-root");
  if (!root || !sections.length) return;

  root.innerHTML = sections
    .map((sec, i) => {
      const id = sec.id || `sec-apostila-${i + 1}`;
      const body = sec.paragraphs?.map((p) => `<p>${escapeHtml(p)}</p>`).join("") || sec.html || "";
      return `
      <article class="study-section" id="${id}" data-section>
        <h3>${escapeHtml(sec.title)}</h3>
        ${body}
        ${enrichmentHtml(sec.enrichment)}
        <label class="mark-read">
          <input type="checkbox" data-section-id="${id}"> Marcar seção como lida
        </label>
      </article>`;
    })
    .join("");

  attachReadCheckboxes();
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

function escapeAttr(str) {
  return escapeHtml(str).replace(/"/g, "&quot;");
}