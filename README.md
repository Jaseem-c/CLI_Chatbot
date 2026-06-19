# CLI Chatbot

A simple command-line chatbot project with three implementations, each powered by a different AI provider: **Groq**, **Google Gemini**, and **OpenAI**.

All three scripts run an interactive loop in the terminal. Type your message, get a reply, and type `exit` or `quit` to stop.

---

## Project Structure

| File         | Provider | Entry point        |
|--------------|----------|--------------------|
| `chatbot.py` | Groq     | Llama 3.3 70B      |
| `main.py`    | Gemini   | Gemini 1.5 Flash   |
| `app.py`     | OpenAI   | GPT-4o mini        |

---

## Setup

### Install dependencies

```bash
pip install groq google-genai openai
```

### API keys

Each provider needs its own API key. Set them as environment variables before running:

| Provider | Environment variable | Get a key |
|----------|----------------------|-----------|
| Groq     | `GROQ_API_KEY`       | [console.groq.com](https://console.groq.com) |
| Gemini   | `GEMINI_API_KEY`     | [aistudio.google.com](https://aistudio.google.com) |
| OpenAI   | `OPENAI_API_KEY`     | [platform.openai.com](https://platform.openai.com) |

**Windows (PowerShell):**

```powershell
$env:GROQ_API_KEY="your-groq-key"
$env:GEMINI_API_KEY="your-gemini-key"
$env:OPENAI_API_KEY="your-openai-key"
```

**macOS / Linux:**

```bash
export GROQ_API_KEY="your-groq-key"
export GEMINI_API_KEY="your-gemini-key"
export OPENAI_API_KEY="your-openai-key"
```

> **Note:** `main.py` (Gemini) and `app.py` (OpenAI) read keys from the environment automatically. For Groq, prefer setting `GROQ_API_KEY` and passing it to the client instead of hardcoding the key in source code.

---

## How to Run

```bash
# Groq
python chatbot.py

# Gemini
python main.py

# OpenAI
python app.py
```

---

## Functionality Differences: Groq vs Gemini vs OpenAI

### Overview

| Feature | Groq (`chatbot.py`) | Gemini (`main.py`) | OpenAI (`app.py`) |
|---------|---------------------|--------------------|--------------------|
| **Default model** | `llama-3.3-70b-versatile` | `gemini-1.5-flash` | `gpt-4o-mini` |
| **API key variable** | `GROQ_API_KEY` | `GEMINI_API_KEY` | `OPENAI_API_KEY` |
| **Python SDK** | `groq` | `google-genai` | `openai` |
| **Conversation memory** | Manual `messages` list | Built-in chat session | Manual `messages` list |
| **System prompt role** | Software engineer (code-focused) | General CLI assistant | General CLI assistant |
| **Typical speed** | Very fast (optimized inference) | Fast | Moderate |
| **Typical cost** | Low / generous free tier | Low / free tier available | Pay-per-token |
| **Model family** | Open-source (Meta Llama) | Google Gemini | OpenAI GPT |

### API key behavior

- **Groq** — Keys are issued from the Groq Cloud console. Groq hosts open-weight models (like Llama) on fast hardware. The API is OpenAI-compatible (`chat.completions`), so the code structure is similar to OpenAI.
- **Gemini** — Keys come from Google AI Studio. The `google-genai` SDK uses `genai.Client()`, which automatically picks up `GEMINI_API_KEY` from the environment. No manual key argument is needed if the variable is set.
- **OpenAI** — Keys come from the OpenAI platform. The `OpenAI()` client reads `OPENAI_API_KEY` from the environment by default. Billing is tied to your OpenAI account and usage.

### How each script handles chat

**Groq and OpenAI** use the same pattern:

- A `messages` list stores the full conversation (`system`, `user`, `assistant` roles).
- Each turn appends the user message, calls `client.chat.completions.create()`, then appends the assistant reply.
- You control memory yourself — useful for trimming or customizing history.

**Gemini** uses a different pattern:

- A chat session is created once with `client.chats.create()`.
- Each turn calls `chat.send_message(user_input)` — the SDK keeps session history for you.
- System instructions are set via `GenerateContentConfig(system_instruction=...)`.

### Configuration (shared vs different)

All three scripts use:

- `TEMPERATURE = 0.7`
- `MAX_TOKENS = 500` (Gemini uses `max_output_tokens`)

They differ in **system prompt** and **default model**, which changes tone and capability:

| Script | System prompt focus |
|--------|---------------------|
| Groq | Expert software engineer — clean code, comments, technical answers |
| Gemini | Helpful, concise CLI assistant |
| OpenAI | Helpful CLI assistant — plain-text code, no markdown |

### When to use which

| Use case | Suggested provider |
|----------|-------------------|
| Fast responses, coding help, low cost | **Groq** |
| Google ecosystem, multimodal (images/video in other APIs), free tier | **Gemini** |
| Strong general reasoning, widely documented, production GPT models | **OpenAI** |

---

## Example Session

```
Groq CLI Chatbot ready. Type 'exit' to quit.

You: What is a Python list comprehension?
Assistant: A list comprehension is a concise way to create lists...

You: exit
Goodbye!
```

---

## Security

- Never commit API keys to version control.
- Use environment variables for all providers.
- Rotate keys if they are ever exposed.

---

## License

This project is provided as-is for learning and local CLI experimentation.
