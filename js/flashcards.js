export function initFlashcards() {
  const deck = document.getElementById("deck");
  if (!deck) return;
  deck.querySelectorAll(".flashcard").forEach((el) => {
    const flip = () => el.classList.toggle("is-flipped");
    el.addEventListener("click", flip);
    el.addEventListener("keydown", (e) => {
      if (e.key === " " || e.key === "Enter") {
        e.preventDefault();
        flip();
      }
    });
  });
}