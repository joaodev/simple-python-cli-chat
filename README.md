# simple-python-cli-chat

A tiny command-line chat that uses the OpenAI Chat Completions API with local fallbacks for simple queries and a basic cost estimator.

## 🚀 Quick start

Prerequisites: **Python 3.10+** (tested with Python 3.12).

1. Create & activate a virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies

```bash
pip install openai python-dotenv
```

3. Add your OpenAI API key to a `.env` file in the project root:

```text
OPENAI_API_KEY=sk-...your-key-here...
```

4. Run the CLI

```bash
python src/main.py
# or (if you want to run the existing venv directly)
./.venv/bin/python src/main.py
```

---

## ✨ Features

- Simple interactive CLI (`src/main.py`) that keeps a chat session.
- Local fallback responses for simple math/facts (no API call, zero cost).
- Integrates with OpenAI via `src/openai_client.py` (uses `gpt-3.5-turbo`).
- Prints a small cost estimate per response.
- Recognizes phrases like `quit`, `exit`, or `end conversation` to stop the session.

---

## 📚 Usage examples

Example session (local fallback - no API usage):

```
Enter a message: What is 2 + 2?
You: What is 2 + 2?
Assistant: 2 + 2 equals 4.
Cost: $0.00000000
```

Example session (fact handled by fallback):

```
Enter a message: What is the capital of France?
You: What is the capital of France?
Assistant: The capital of France is Paris.
Cost: $0.00000000
```

Example session (OpenAI model reply — cost shown depends on tokens used):

```
Enter a message: Tell me a joke
You: Tell me a joke
Assistant: Why did the programmer quit his job? Because he didn't get arrays. 😄
Cost: $0.00012345  # actual value depends on the API response usage
```

End conversation (prints a call id when conversation ends):

```
Enter a message: quit
call_abc123...   # printed call id when conversation/tool signals end
You: quit
Assistant:
Cost: $0.00000000
```

---

## 🔧 Configuration & implementation notes

- The client expects `OPENAI_API_KEY` in the environment (loaded from `.env`). If missing, `OpenAIClient` raises an error.
- Local fallback logic and cost calculation live in `src/chat_session.py`.
- OpenAI integration is implemented in `src/openai_client.py`.

> Tip: Add more local fallbacks in `ChatSession.local_fallback_response` to reduce API calls and cost.

---

## 🐞 Troubleshooting

- "OPENAI_API_KEY is not set" — create `.env` with your key.
- API errors — check network and API key/quotas.

---

## 🧩 Extending

- Add fallback handlers in `ChatSession.local_fallback_response`.
- Swap model or update `create_completion` in `OpenAIClient` to change behavior.

---

If you'd like, I can also add a `requirements.txt`, example `.env.example`, or expand the README with contribution/deployment instructions. ✨