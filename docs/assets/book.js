"use strict";
for (const block of document.querySelectorAll(".listing")) {
  const button = document.createElement("button");
  button.type = "button";
  button.textContent = "Копіювати";
  button.setAttribute("aria-live", "polite");
  block.querySelector("header").append(button);
  button.addEventListener("click", async () => {
    const code = block.querySelector("code");
    try {
      await navigator.clipboard.writeText(code.textContent);
      button.textContent = "Скопійовано";
    } catch {
      const selection = window.getSelection();
      const range = document.createRange();
      range.selectNodeContents(code);
      selection.removeAllRanges();
      selection.addRange(range);
      button.textContent = "Код виділено";
    }
    setTimeout(() => { button.textContent = "Копіювати"; }, 2300);
  });
}
