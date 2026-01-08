import os
import requests
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

from google import genai

# ---------- setup ----------
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise RuntimeError("GEMINI_API_KEY not set")

client = genai.Client(api_key=GEMINI_API_KEY)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- models ----------
class URLRequest(BaseModel):
    url: str

# ---------- helpers ----------
def fetch_clean_text(url: str) -> str:
    if not url.startswith(("http://", "https://")):
        raise HTTPException(
            status_code=400,
            detail="URL must start with http:// or https://"
        )

    try:
        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )
        response.raise_for_status()
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    text = " ".join(soup.stripped_strings)

    if not text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found"
        )

    return text[:8000]

def summarize_text(text: str) -> str:
    prompt = f"""
Summarize the following webpage content in 5–7 concise bullet points.
Be factual. No fluff.

Content:
{text}
"""

    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt
        )

        return response.text

    except Exception as e:
        raise HTTPException(
            status_code=503,
            detail=f"Gemini API error: {e}"
        )

# ---------- routes ----------
@app.post("/summarize")
def summarize(request: URLRequest):
    print("REQUEST URL:", request.url)
    clean_text = fetch_clean_text(request.url)
    summary = summarize_text(clean_text)
    return {"summary": summary}
