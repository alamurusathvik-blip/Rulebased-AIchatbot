"""
Rule-Based AI Chatbot — White Box Architecture
================================================
A deterministic chatbot built on the IPO (Input-Process-Output) model.

Architecture:
  ┌───────────┐     ┌──────────────────┐     ┌────────────┐
  │   INPUT   │ ──▶ │     PROCESS      │ ──▶ │   OUTPUT   │
  │ raw user  │     │ sanitize → lookup│     │  response   │
  │  text     │     │  in knowledge    │     │  to user    │
  └───────────┘     │  base (dict)     │     └────────────┘
                    └──────────────────┘

Knowledge Base: Python dict  →  O(1) average-case lookup
Fallback:       dict.get()   →  default response for unknown intents
Kill Command:   'exit'       →  breaks the heartbeat loop
"""

# ──────────────────────────────────────────────
# 1. KNOWLEDGE BASE  (Dictionary / Hash Map)
# ──────────────────────────────────────────────
# Each key is a recognised user intent (already lowercase).
# Each value is the chatbot's deterministic response.

knowledge_base: dict[str, str] = {
    "hello":        "Hello there! How can I help you today?",
    "hi":           "Hi! Nice to meet you. What can I do for you?",
    "how are you":  "I'm just a program, but thanks for asking! How can I assist you?",
    "your name":    "I'm RuleBot - a deterministic, rule-based chatbot.",
    "help":         "Sure! You can ask me things like 'hello', 'how are you', "
                    "'your name', 'what can you do', or type 'exit' to quit.",
    "what can you do": "I can greet you, tell you my name, and demonstrate "
                       "how a rule-based chatbot works using a dictionary lookup!",
    "thank you":    "You're welcome! Is there anything else I can help with?",
    "thanks":       "No problem at all! Feel free to ask me anything.",
    "bye":          "Goodbye! Have a great day!",
}

# Fallback response used when input doesn't match any key
FALLBACK_RESPONSE: str = "I do not understand. Type 'help' to see what I can do."

# Kill command that terminates the heartbeat loop
KILL_COMMAND: str = "exit"


# ──────────────────────────────────────────────
# 2. HELPER FUNCTIONS  (IPO stages)
# ──────────────────────────────────────────────

def sanitize_input(raw_input: str) -> str:
    """INPUT stage — normalise raw user text.

    Converts to lowercase and strips leading/trailing whitespace
    so that dictionary lookups are case- and space-insensitive.
    """
    return raw_input.lower().strip()


def generate_response(sanitized_input: str) -> str:
    """PROCESS stage — look up the intent in the knowledge base.

    Uses dict.get() for O(1) average-case lookup.
    Returns the fallback response when the key is absent.
    """
    return knowledge_base.get(sanitized_input, FALLBACK_RESPONSE)


def display_response(response: str) -> None:
    """OUTPUT stage — present the response to the user."""
    print(f"[RuleBot]: {response}")


# ──────────────────────────────────────────────
# 3. HEARTBEAT  (Main Loop)
# ──────────────────────────────────────────────

def main() -> None:
    """Run the chatbot's continuous heartbeat loop.

    The loop follows the IPO cycle on every iteration:
      1. INPUT   — read and sanitize user text
      2. PROCESS — look up response in knowledge base
      3. OUTPUT  — display the response

    The loop breaks when the kill command ('exit') is received.
    """
    print("=" * 50)
    print("  [BOT] RuleBot -- Rule-Based AI Chatbot")
    print("  Type 'help' for options or 'exit' to quit.")
    print("=" * 50)

    # ── Heartbeat: keeps the chatbot alive ──
    while True:
        # ── STAGE 1: INPUT ──
        raw = input("\n[You]: ")
        clean = sanitize_input(raw)

        # ── Kill-command check ──
        if clean == KILL_COMMAND:
            print("\n[RuleBot]: Goodbye! Shutting down.")
            break                       # break the heartbeat

        # ── STAGE 2: PROCESS ──
        response = generate_response(clean)

        # ── STAGE 3: OUTPUT ──
        display_response(response)


# ──────────────────────────────────────────────
# 4. ENTRY POINT
# ──────────────────────────────────────────────

if __name__ == "__main__":
    main()
