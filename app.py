import os
from openai import OpenAI

client = OpenAI()  # reads OPENAI_API_KEY from env

# --- configuration ---
SYSTEM_PROMPT = """You are a helpful CLI assistant.
Be concise. Format code in plain text (no markdown).
If you don't know something, say so."""

TEMPERATURE = 0.7
MAX_TOKENS = 500
MODEL = "gpt-4o-mini"

# --- conversation history (this IS the memory) ---
messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

def chat(user_input):
    messages.append({"role": "user", "content": user_input})
    
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS
    )
    
    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    
    return reply

# --- main loop ---
print("CLI Chatbot ready. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").strip()
    
    if not user_input:
        continue
    if user_input.lower() in ["exit", "quit"]:
        break
    
    reply = chat(user_input)
    print(f"\nAssistant: {reply}\n")

print("Goodbye!")