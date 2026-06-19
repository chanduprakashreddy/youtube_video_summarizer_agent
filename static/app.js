const form = document.querySelector("#summary-form");
const urlInput = document.querySelector("#youtube-url");
const submitButton = document.querySelector("#submit-button");
const statusMessage = document.querySelector("#status-message");
const tabButtons = document.querySelectorAll(".tab-button");
const panelTitle = document.querySelector("#panel-title");
const copyButton = document.querySelector("#copy-button");
const metricVideo = document.querySelector("#metric-video");
const metricWords = document.querySelector("#metric-words");

const panels = {
  summary: document.querySelector("#summary"),
  notes: document.querySelector("#notes"),
  takeaways: document.querySelector("#takeaways"),
  actions: document.querySelector("#actions"),
};

const titles = {
  summary: "Summary",
  notes: "Detailed Notes",
  takeaways: "Key Takeaways",
  actions: "Action Items",
};

function setActivePanel(target) {
  tabButtons.forEach((button) => {
    button.classList.toggle("active", button.dataset.target === target);
  });

  Object.entries(panels).forEach(([key, panel]) => {
    panel.classList.toggle("active", key === target);
  });

  panelTitle.textContent = titles[target];
}

function setLoading(isLoading) {
  submitButton.disabled = isLoading;
  submitButton.classList.toggle("is-loading", isLoading);
  urlInput.disabled = isLoading;
}

function setStatus(message, isError = false) {
  statusMessage.textContent = message;
  statusMessage.classList.toggle("error", isError);
}

function markdownishToHtml(text) {
  const escaped = text
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");

  return escaped
    .replace(/^## (.*)$/gm, "<h3>$1</h3>")
    .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>");
}

function renderResults(data) {
  metricVideo.textContent = data.video_id;
  metricWords.textContent = Number(data.word_count).toLocaleString();

  panels.summary.innerHTML = markdownishToHtml(data.summary);
  panels.notes.innerHTML = markdownishToHtml(data.notes);
  panels.takeaways.innerHTML = markdownishToHtml(data.takeaways);
  panels.actions.innerHTML = markdownishToHtml(data.action_items);

  setActivePanel("summary");
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const url = urlInput.value.trim();
  if (!url) {
    setStatus("Enter a YouTube URL to begin.", true);
    return;
  }

  setLoading(true);
  setStatus("Fetching transcript and asking Gemini to prepare your analysis...");

  try {
    const response = await fetch("/summarize", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ url }),
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Unable to summarize this video.");
    }

    renderResults(data);
    setStatus("Analysis complete.");
  } catch (error) {
    setStatus(error.message, true);
  } finally {
    setLoading(false);
  }
});

tabButtons.forEach((button) => {
  button.addEventListener("click", () => setActivePanel(button.dataset.target));
});

copyButton.addEventListener("click", async () => {
  const activePanel = document.querySelector(".result-content.active");
  const text = activePanel.textContent.trim();

  if (!text || text.includes("Paste a YouTube link")) {
    setStatus("There is no generated content to copy yet.", true);
    return;
  }

  await navigator.clipboard.writeText(text);
  setStatus(`${panelTitle.textContent} copied to clipboard.`);
});
