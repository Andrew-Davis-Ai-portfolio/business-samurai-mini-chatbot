# 🔥 Flame Mini Chatbot — *Business Samurai* (Creative Demo)

A lightweight, creative chatbot that runs locally with **Gradio**.  
It supports two modes:

1) **Live LLM Mode (OpenAI)** — if `OPENAI_API_KEY` is set, the bot uses OpenAI responses.  
2) **Local Demo Mode** — if no key is present, it generates playful, on-brand replies using a small rule-based function so recruiters can still click **Run** and see it work.

---

## ✨ Persona
**Business Samurai** — calm, precise, a little playful.  
Guiding principle: *“Once forged, the blade no longer proves itself — it performs.”* ⚔️🔥

---

## 🚀 Quick Start

### 1) Create & activate a virtual env (optional but recommended)
```bash
python3 -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

### 2) Install requirements
```bash
pip install -r requirements.txt
```

### 3a) Run in **Local Demo Mode** (no API key needed)
```bash
python app.py
```

### 3b) Run in **OpenAI Mode**
Create a `.env` file (or export env var) with your key:
```bash
cp .env.example .env
# edit .env and paste your key
python app.py
```

The app will open a local Gradio UI (printed URL).

---

## 🧩 Files
- `app.py` — main app (Gradio UI + two backends: OpenAI or Local Demo)
- `requirements.txt` — deps for quick install
- `.env.example` — sample env file for OpenAI key
- `assets/cover.png` — placeholder cover image (replace with brand art)
- `LICENSE` — MIT, free to use in your portfolio
- `README.md` — this file
