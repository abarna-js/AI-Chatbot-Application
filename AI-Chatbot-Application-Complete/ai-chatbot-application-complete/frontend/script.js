const form = document.getElementById("chatForm");
const input = document.getElementById("userInput");
const messages = document.getElementById("chatMessages");
const sendButton = document.getElementById("sendButton");
const personality = document.getElementById("personality");

function addMessage(role, text) {
  document.getElementById("welcome")?.remove();
  const row = document.createElement("div");
  row.className = `message ${role}`;
  const avatar = document.createElement("div");
  avatar.className = "avatar";
  avatar.textContent = role === "user" ? "Y" : "✦";
  const bubble = document.createElement("div");
  bubble.className = "bubble";
  bubble.textContent = text;
  row.append(avatar, bubble);
  messages.appendChild(row);
  messages.scrollTop = messages.scrollHeight;
}

async function sendMessage(value) {
  const message = value.trim();
  if (!message || sendButton.disabled) return;
  addMessage("user", message);
  input.value = "";
  input.style.height = "auto";
  sendButton.disabled = true;

  const typing = document.createElement("div");
  typing.className = "typing";
  typing.id = "typing";
  typing.textContent = "AI is typing…";
  messages.appendChild(typing);
  messages.scrollTop = messages.scrollHeight;

  try {
    const response = await fetch("/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({message, personality: personality.value})
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "The request could not be completed.");
    addMessage("assistant", data.reply);
  } catch (error) {
    addMessage("assistant", `Sorry, ${error.message}`);
  } finally {
    document.getElementById("typing")?.remove();
    sendButton.disabled = false;
    input.focus();
  }
}

form.addEventListener("submit", event => {
  event.preventDefault();
  sendMessage(input.value);
});
input.addEventListener("input", () => {
  input.style.height = "auto";
  input.style.height = `${Math.min(input.scrollHeight, 130)}px`;
});
input.addEventListener("keydown", event => {
  if (event.key === "Enter" && !event.shiftKey) {
    event.preventDefault();
    form.requestSubmit();
  }
});
document.querySelectorAll(".suggestion").forEach(button =>
  button.addEventListener("click", () => sendMessage(button.textContent))
);

async function resetConversation() {
  try {
    await fetch("/reset", {method: "POST"});
    messages.innerHTML = `
      <div class="welcome" id="welcome">
        <div class="welcome-icon">✦</div>
        <h1>What can I help you with?</h1>
        <p>Ask a question, explore an idea, or get help with your studies and projects.</p>
        <div class="suggestions">
          <button class="suggestion">What is Artificial Intelligence?</button>
          <button class="suggestion">Give me an example of Machine Learning.</button>
          <button class="suggestion">How can I improve my Python skills?</button>
          <button class="suggestion">Suggest a mini project for students.</button>
        </div>
      </div>`;
    document.querySelectorAll(".suggestion").forEach(button =>
      button.addEventListener("click", () => sendMessage(button.textContent))
    );
  } catch {
    addMessage("assistant", "Unable to reset the conversation. Please try again.");
  }
}
document.getElementById("newChat").addEventListener("click", resetConversation);
document.getElementById("clearChat").addEventListener("click", resetConversation);
