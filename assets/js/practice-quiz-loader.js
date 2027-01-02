function loadPracticeQuiz(render) {
  const container = document.getElementById("quiz-container");
  const status = document.getElementById("quiz-status");
  const retry = document.getElementById("quiz-retry-button");
  const submit = document.getElementById("submit-button");

  async function load() {
    const fromRetry = document.activeElement === retry;
    submit.disabled = true;
    retry.disabled = true;
    status.textContent = "Loading practice questions…";
    try {
      const response = await fetch(container.dataset.bank);
      if (!response.ok) {
        throw new Error("Quiz bank returned HTTP " + response.status);
      }
      const questions = await response.json();
      if (!Array.isArray(questions) || !questions.length) {
        throw new Error("Quiz bank is empty or invalid");
      }
      render(questions);
      status.textContent = "";
      const focusQuestion = fromRetry
        && (document.activeElement === retry || document.activeElement === document.body);
      retry.hidden = true;
      submit.disabled = false;
      if (focusQuestion) {
        document.getElementById("question").focus();
      }
    } catch (error) {
      status.textContent = "Could not load the practice questions.";
      retry.hidden = false;
      retry.disabled = false;
      console.error("Quiz bank load failed:", error);
    }
  }

  retry.addEventListener("click", load);
  load();
}
