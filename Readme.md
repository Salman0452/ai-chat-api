# AI Chat API

A **production-ready AI chat backend** built with **FastAPI** and OpenAI/Groq LLMs, featuring:

- JSON-only AI responses
- Sliding window memory for conversation context
- Pydantic input/output validation
- Configurable temperature for stable outputs
- Secure and safe prompt handling

---

## Features

- **FastAPI backend** with `/chat` POST endpoint
- **Memory layer** to maintain last N messages per user
- **Schema enforcement** using Pydantic
- **Prompt engineering** for reliable, structured JSON output
- **Environment-based configuration** (.env) for API keys, model, and temperature

---

## Installation

1. Clone the repo:

```bash
git clone https://github.com/YOUR_USERNAME/ai-chat-api.git
cd ai-chat-api

pip install -r requirements.txt

OPENAI_API_KEY=your_api_key_here
MODEL_NAME=gpt-4o-mini
TEMPERATURE=0.3

uvicorn app.main:app --reload
```