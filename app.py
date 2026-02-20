import os
from pathlib import Path
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

ROOT = Path(__file__).parent

app = FastAPI()
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

class Req(BaseModel):
    data: str

CAREERS = {
    "talk": ["Sales Manager", "Life Coach", "Podcast Host"],
    "people": ["HR Specialist", "Community Manager", "Social Worker"],
    "game": ["Game Designer", "Esports Coach", "QA Tester"],
    "draw": ["UI Designer", "Illustrator", "Art Director"],
    "code": ["Software Engineer", "DevOps Engineer", "Tech Lead"],
    "write": ["Content Writer", "Copywriter", "Technical Writer"],
    "music": ["Music Producer", "Sound Designer", "Music Therapist"],
    "teach": ["Educator", "Instructional Designer", "Corporate Trainer"],
    "cook": ["Chef", "Food Blogger", "Nutritionist"],
    "sport": ["Personal Trainer", "Sports Coach", "Athletic Director"],
    "math": ["Data Analyst", "Actuary", "Quantitative Researcher"],
    "design": ["Product Designer", "Brand Strategist", "UX Researcher"],
    "build": ["Civil Engineer", "Architect", "Project Manager"],
    "animal": ["Veterinarian", "Wildlife Biologist", "Animal Trainer"],
    "photo": ["Photographer", "Video Editor", "Creative Director"],
    "sell": ["Sales Executive", "E-commerce Manager", "Marketing Lead"],
    "help": ["Counselor", "Social Worker", "Nonprofit Manager"],
    "read": ["Editor", "Librarian", "Research Analyst"],
    "fix": ["Mechanical Engineer", "IT Support Specialist", "Maintenance Manager"],
    "lead": ["Operations Manager", "Team Lead", "Executive Director"],
}

def local_match(text: str) -> str:
    text = text.lower()
    found = []
    for kw, jobs in CAREERS.items():
        if kw in text:
            found.extend(jobs)
    if not found:
        found = ["Entrepreneur", "Freelance Consultant", "Product Manager"]
    seen = []
    for j in found:
        if j not in seen:
            seen.append(j)
    top = seen[:3]
    return "\n".join(f"{i+1}. {j}" for i, j in enumerate(top))

@app.get("/")
async def index():
    return HTMLResponse((ROOT / "index.html").read_text())

@app.post("/solve")
async def solve(req: Req):
    data = req.data.strip()
    if not data:
        return {"output": "Please describe your skills to get career suggestions."}

    key = os.getenv("GROQ_API_KEY")
    if key:
        try:
            async with httpx.AsyncClient(timeout=8) as client:
                r = await client.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
                    json={
                        "model": "llama-3.3-70b-versatile",
                        "messages": [
                            {"role": "system", "content": "You are a career advisor. Given a person's skills or interests, return exactly 3 unique creative job titles as a numbered list. No explanation, just the list."},
                            {"role": "user", "content": f"Skills/interests: {data}"}
                        ],
                        "max_tokens": 120
                    }
                )
                result = r.json()["choices"][0]["message"]["content"].strip()
                return {"output": result}
        except Exception:
            pass

    or_key = os.getenv("OPENROUTER_API_KEY")
    if or_key:
        try:
            async with httpx.AsyncClient(timeout=8) as client:
                r = await client.post(
                    "https://openrouter.ai/api/v1/chat/completions",
                    headers={"Authorization": f"Bearer {or_key}", "Content-Type": "application/json"},
                    json={
                        "model": "meta-llama/llama-3.1-8b-instruct:free",
                        "messages": [
                            {"role": "system", "content": "You are a career advisor. Given skills, return exactly 3 unique job titles as a numbered list. No explanation."},
                            {"role": "user", "content": f"Skills: {data}"}
                        ],
                        "max_tokens": 120
                    }
                )
                result = r.json()["choices"][0]["message"]["content"].strip()
                return {"output": result}
        except Exception:
            pass

    return {"output": local_match(data)}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
