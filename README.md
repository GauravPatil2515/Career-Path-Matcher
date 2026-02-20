# Career Path Matcher

Tell the AI what you are good at and get 3 unique job ideas.

## Demo

**Live Demo:** `https://YOUR-APP-NAME.onrender.com`

---

## Deploy on Render (Free Tier)

1. Push this repo to GitHub.
2. Go to [https://render.com](https://render.com) and create a **New Web Service**.
3. Connect your GitHub repo.
4. Set the following:
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python app.py`
5. Add environment variables (optional — see below).
6. Click **Deploy**.

---

## Environment Variables

| Variable | Required | Description |
|---|---|---|
| `GROQ_API_KEY` | Optional | Groq API key for LLM responses |
| `OPENROUTER_API_KEY` | Optional | OpenRouter fallback API key |
| `PORT` | Auto-set by Render | Port to run the server on |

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
