const API_URL = "http://127.0.0.1:5000/api/analyze";
const requestText = document.getElementById("requestText");
const analyzeBtn = document.getElementById("analyzeBtn");
const errorBox = document.getElementById("error");
const results = document.getElementById("results");

requestText.addEventListener("input", () => {
  document.getElementById("charCount").textContent = `${requestText.value.length} characters`;
});

function fillList(id, items) {
  const list = document.getElementById(id);
  list.replaceChildren();
  (items || []).forEach(item => {
    const li = document.createElement("li");
    li.textContent = item;
    list.appendChild(li);
  });
  if (!items || items.length === 0) {
    const li = document.createElement("li");
    li.textContent = "Nothing identified yet.";
    list.appendChild(li);
  }
}

analyzeBtn.addEventListener("click", async () => {
  const message = requestText.value.trim();
  errorBox.textContent = "";
  if (message.length < 20) {
    errorBox.textContent = "Please paste a more detailed client request (at least 20 characters).";
    return;
  }
  analyzeBtn.disabled = true;
  analyzeBtn.textContent = "Analyzing...";
  try {
    const response = await fetch(API_URL, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({client_message: message})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Analysis failed.");
    fillList("confirmedList", data.confirmed);
    fillList("unclearList", data.unclear);
    fillList("missingList", data.missing);
    fillList("questionsList", data.questions);
    document.getElementById("confirmedCount").textContent = data.confirmed.length;
    document.getElementById("unclearCount").textContent = data.unclear.length;
    document.getElementById("missingCount").textContent = data.missing.length;
    document.getElementById("scoreValue").textContent = `${data.readiness_score}%`;
    document.getElementById("briefOutput").value = data.project_brief;
    results.classList.remove("hidden");
    results.scrollIntoView({behavior:"smooth", block:"start"});
  } catch (error) {
    errorBox.textContent = `${error.message} Make sure the Flask backend is running.`;
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.innerHTML = 'Analyze request <span>→</span>';
  }
});

document.getElementById("copyBrief").addEventListener("click", async () => {
  const text = document.getElementById("briefOutput").value;
  try {
    await navigator.clipboard.writeText(text);
    document.getElementById("copyBrief").textContent = "Copied!";
    setTimeout(() => document.getElementById("copyBrief").textContent = "Copy brief", 1500);
  } catch {
    document.getElementById("briefOutput").select();
    document.execCommand("copy");
  }
});
