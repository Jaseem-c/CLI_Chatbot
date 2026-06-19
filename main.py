import os
from google import genai
from google.genai import types

client = genai.Client()  # reads GEMINI_API_KEY from env

# --- configuration ---
SYSTEM_PROMPT = """You are a helpful CLI assistant.
Be concise. If you don't know something, say so."""

MODEL       = "gemini-1.5-flash"
TEMPERATURE = 0.7
MAX_TOKENS  = 500

# --- create a chat session (handles memory automatically) ---
chat = client.chats.create(
    model=MODEL,
    config=types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=TEMPERATURE,
        max_output_tokens=MAX_TOKENS,
    )
)

# --- main loop ---
print("Gemini CLI Chatbot ready. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").strip()
    if not user_input: continue
    if user_input.lower() in ["exit", "quit"]: break

    response = chat.send_message(user_input)
    print(f"\nAssistant: {response.text}\n")

print("Goodbye!")