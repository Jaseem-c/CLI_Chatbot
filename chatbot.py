import os
from groq import Groq


client = Groq(api_key="")

# --- configuration ---
SYSTEM_PROMPT = "You are an expert software engineer. Write clean code with comments. Be concise and technical."

MODEL       = "llama-3.3-70b-versatile"
TEMPERATURE = 0.7
MAX_TOKENS  = 500

# --- conversation history (manual, like OpenAI) ---
messages = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

# --- main loop ---
print("Groq CLI Chatbot ready. Type 'exit' to quit.\n")

while True:
    user_input = input("You: ").strip()
    if not user_input: continue
    if user_input.lower() in ["exit", "quit"]: break

    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=TEMPERATURE,
        max_tokens=MAX_TOKENS,
    )

    reply = response.choices[0].message.content
    messages.append({"role": "assistant", "content": reply})
    print(f"\nAssistant: {reply}\n")

print("Goodbye!")