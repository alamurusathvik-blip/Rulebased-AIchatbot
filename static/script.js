/**
 * RuleBot — Frontend Logic
 * Handles message sending, typing indicator, and quick replies.
 */

const chatMessages   = document.getElementById("chatMessages");
const chatForm       = document.getElementById("chatForm");
const userInput      = document.getElementById("userInput");
const typingIndicator = document.getElementById("typingIndicator");
const quickReplies   = document.getElementById("quickReplies");

// ── Helpers ──

/** Return a formatted time string like "10:32 AM" */
function getTimeStamp() {
    return new Date().toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
}

/** Scroll the chat area to the very bottom */
function scrollToBottom() {
    requestAnimationFrame(() => {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    });
}

/** Create and append a message bubble */
function addMessage(text, sender = "bot") {
    const isUser = sender === "user";

    const wrapper = document.createElement("div");
    wrapper.classList.add("message", isUser ? "message--user" : "message--bot");

    wrapper.innerHTML = `
        <div class="message__avatar"><span>${isUser ? "U" : "R"}</span></div>
        <div class="message__bubble">
            ${escapeHTML(text)}
            <span class="message__time">${getTimeStamp()}</span>
        </div>
    `;

    chatMessages.appendChild(wrapper);
    scrollToBottom();
}

/** Prevent XSS by escaping user-supplied text */
function escapeHTML(str) {
    const div = document.createElement("div");
    div.textContent = str;
    return div.innerHTML;
}

/** Show / hide the typing indicator */
function showTyping(show) {
    typingIndicator.classList.toggle("visible", show);
    if (show) scrollToBottom();
}


// ── Chat API ──

async function sendMessage(text) {
    if (!text.trim()) return;

    // Show user bubble
    addMessage(text, "user");
    userInput.value = "";
    userInput.focus();

    // Show typing indicator
    showTyping(true);

    try {
        const res = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text }),
        });

        const data = await res.json();

        // Simulate a small "thinking" delay for realism
        await new Promise((r) => setTimeout(r, 500 + Math.random() * 400));

        showTyping(false);
        addMessage(data.reply, "bot");
    } catch {
        showTyping(false);
        addMessage("Oops — couldn't reach the server. Is Flask running?", "bot");
    }
}


// ── Event Listeners ──

chatForm.addEventListener("submit", (e) => {
    e.preventDefault();
    sendMessage(userInput.value);
});

quickReplies.addEventListener("click", (e) => {
    const btn = e.target.closest(".quick-btn");
    if (btn) sendMessage(btn.dataset.msg);
});

// Allow Enter to send, Shift+Enter for newline (future textarea upgrade)
userInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        chatForm.dispatchEvent(new Event("submit"));
    }
});


// ── Welcome Message on Load ──

window.addEventListener("DOMContentLoaded", () => {
    setTimeout(() => {
        addMessage(
            "Hi! I'm RuleBot — a rule-based AI chatbot. Type 'help' to see what I can do, or tap a quick reply below!",
            "bot"
        );
    }, 400);
});
