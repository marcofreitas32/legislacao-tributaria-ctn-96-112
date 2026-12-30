const READ_KEY = "estudo-tributario-read-sections";

export function getReadSections() {
  try {
    return new Set(JSON.parse(localStorage.getItem(READ_KEY) || "[]"));
  } catch {
    return new Set();
  }
}

function saveReadSections(set) {
  localStorage.setItem(READ_KEY, JSON.stringify([...set]));
}

export function updateProgress() {
  const sections = document.querySelectorAll("[data-section][id^='sec-']");
  const read = getReadSections();
  let done = 0;
  sections.forEach((sec) => {
    if (read.has(sec.id)) done++;
  });
  const total = sections.length || 1;
  const pct = Math.round((done / total) * 100);
  const fill = document.getElementById("progress-fill");
  const pctEl = document.getElementById("progress-pct");
  const bar = fill?.parentElement;
  if (fill) fill.style.width = `${pct}%`;
  if (pctEl) pctEl.textContent = `${pct}%`;
  if (bar) bar.setAttribute("aria-valuenow", String(pct));
}

function buildTocFromSections() {
  const studySections = document.querySelectorAll(".study-section[id]");
  const toc = document.getElementById("toc");
  const placeholder = document.getElementById("toc-placeholder");
  if (!toc || !studySections.length) return;

  placeholder?.remove();
  const ul = document.createElement("ul");
  ul.className = "toc-list";
  ul.id = "toc-list";

  const staticLinks = [
    { href: "#sec-inicio", label: "Início" },
    ...[...studySections].map((s) => ({
      href: `#${s.id}`,
      label: s.querySelector("h3")?.textContent || s.id,
    })),
    { href: "#sec-complementos", label: "Complementos" },
    { href: "#sec-flashcards", label: "Flashcards" },
    { href: "#sec-quiz", label: "Quiz" },
    { href: "#sec-glossario", label: "Glossário" },
  ];

  const read = getReadSections();

  staticLinks.forEach(({ href, label }) => {
    const li = document.createElement("li");
    const a = document.createElement("a");
    a.href = href;
    a.textContent = label;
    const id = href.slice(1);
    if (read.has(id)) a.classList.add("is-done");
    li.appendChild(a);
    ul.appendChild(li);
  });

  toc.appendChild(ul);
  bindTocActiveState();
}

function bindTocActiveState() {
  const links = document.querySelectorAll(".toc-list a");
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          const id = entry.target.id;
          links.forEach((a) => {
            a.classList.toggle("is-active", a.getAttribute("href") === `#${id}`);
          });
        }
      });
    },
    { rootMargin: "-40% 0px -50% 0px", threshold: 0 }
  );

  document.querySelectorAll("[data-section]").forEach((sec) => observer.observe(sec));
}

export function initNavigation() {
  buildTocFromSections();

  document.addEventListener("change", (e) => {
    if (e.target.matches(".mark-read input[type='checkbox']")) {
      const sectionId = e.target.dataset.sectionId;
      const read = getReadSections();
      if (e.target.checked) read.add(sectionId);
      else read.delete(sectionId);
      saveReadSections(read);
      const link = document.querySelector(`.toc-list a[href="#${sectionId}"]`);
      link?.classList.toggle("is-done", e.target.checked);
      updateProgress();
    }
  });

  const search = document.getElementById("search-input");
  search?.addEventListener("input", () => {
    const q = search.value.trim().toLowerCase();
    document.querySelectorAll(".study-section, .panel").forEach((block) => {
      if (!q) {
        block.classList.remove("search-hit");
        return;
      }
      const text = block.textContent?.toLowerCase() || "";
      block.classList.toggle("search-hit", text.includes(q));
    });
  });

  buildTocFromSections();
  updateProgress();
}

export function attachReadCheckboxes() {
  document.querySelectorAll(".study-section").forEach((sec) => {
    if (sec.querySelector(".mark-read")) return;
    const read = getReadSections();
    const wrap = document.createElement("label");
    wrap.className = "mark-read";
    wrap.innerHTML = `<input type="checkbox" data-section-id="${sec.id}" ${
      read.has(sec.id) ? "checked" : ""
    }> Marcar seção como lida`;
    sec.appendChild(wrap);
  });
  buildTocFromSections();
  updateProgress();
}