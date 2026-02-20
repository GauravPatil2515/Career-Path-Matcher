# Career Path Matcher

Tell the AI what you are good at and get 3 unique job ideas.

## Demo

**Live Demo:** `https://career-path-matcher.vercel.app`

---

## Deploy on Vercel (Free Tier)

1. Push this repo to GitHub.
2. Go to [https://vercel.com](https://vercel.com) and click **Add New Project**.
3. Import your GitHub repo `GauravPatil2515/Career-Path-Matcher`.
4. Framework Preset: **Other**.
5. Click **Environment Variables** and add:
   - `GROQ_API_KEY` → your Groq API key
6. Click **Deploy**.

Vercel auto-detects `vercel.json` and deploys FastAPI as a serverless function.

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Optional | Groq API key for LLM responses |
| `OPENROUTER_API_KEY` | Optional | OpenRouter fallback API key |

If no API key is set, the app falls back to built-in keyword-based career matching.

---

## Local Run

```bash
pip install -r requirements.txt
python app.py
```

Then open `http://localhost:8000` in your browser.

To use an AI model locally:

```bash
export GROQ_API_KEY=your_key_here
python app.py
```
