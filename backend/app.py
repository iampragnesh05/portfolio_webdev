import json
import os
import re
import time
from typing import Any, Dict, List, Optional

import requests
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


# =========================
# ENV
# =========================
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3-flash-preview").strip()  # example from docs :contentReference[oaicite:2]{index=2}
FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN", "http://127.0.0.1:5500").strip()
REQUEST_TIMEOUT_S = float(os.getenv("REQUEST_TIMEOUT_S", "30"))

PORTFOLIO_PATH = os.path.join(os.path.dirname(__file__), "portfolio.json")


# =========================
# HELPERS (basic safety)
# =========================
TAG_RE = re.compile(r"<[^>]+>")

def strip_html(text: str) -> str:
    return TAG_RE.sub("", text or "")

def clamp(text: str, max_len: int) -> str:
    text = (text or "").strip()
    return text if len(text) <= max_len else text[:max_len].rstrip() + "…"

def safe_text(text: str) -> str:
    text = strip_html(str(text))
    text = text.replace("\x00", "")
    return clamp(text, 500)

def load_portfolio() -> Dict[str, Any]:
    with open(PORTFOLIO_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def build_system_prompt(portfolio: Dict[str, Any]) -> str:
    portfolio_json = json.dumps(portfolio, ensure_ascii=False, indent=2)
    return f"""
You are PortfolioBot for Pragnesh Shrimal’s portfolio.

STRICT RULES:
- Only answer using PORTFOLIO_JSON. Never invent facts.
- If user asks outside portfolio scope, say: “I can only answer about Pragnesh’s portfolio” and suggest 3 relevant questions.
- Keep replies concise (1–6 sentences). Use bullets only when listing.
- Always include links when relevant (project URLs, LinkedIn, email).
- If asked “Who are you?” or “Tell me about yourself”, give: title + 2-line summary + top 3 skills + 2 projects.
- Plain text only. No HTML. No code blocks.

Answer style:
- Friendly WhatsApp tone, but professional.
- Prefer concrete details (tools, outcomes) over generic statements.

PORTFOLIO_JSON:
{portfolio_json}
""".strip()

def build_prompt(system_prompt: str, history: List[Dict[str, str]], user_msg: str) -> str:
    # We embed system prompt + short history as plain text.
    # (Gemini also supports system instructions, but this is the simplest robust approach.)
    lines = [system_prompt, "", "Conversation:"]
    for h in history[-12:]:
        role = h.get("role", "")
        content = safe_text(h.get("content", ""))
        if role in ("user", "assistant") and content:
            speaker = "User" if role == "user" else "Pragnesh"
            lines.append(f"{speaker}: {content}")
    lines.append(f"User: {user_msg}")
    lines.append("Pragnesh:")
    return "\n".join(lines)


# =========================
# SCHEMAS
# =========================
class ChatRequest(BaseModel):
    message: str = Field(..., description="User message")
    session_id: str = Field(..., description="Client session id")
    history: List[Dict[str, str]] = Field(default_factory=list, description="[{role, content}, ...]")


class ChatResponse(BaseModel):
    reply: str
    model: str
    latency_ms: int


# =========================
# APP
# =========================
app = FastAPI(title="PortfolioBot API (Gemini)", version="2.0.0")

# CORS configuration: support wildcard or specific origin
if FRONTEND_ORIGIN == "*":
    # Allow all origins (development only)
    cors_origins = ["*"]
else:
    # Allow specific origin(s) - split by comma if multiple
    cors_origins = [origin.strip() for origin in FRONTEND_ORIGIN.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"ok": True, "model": GEMINI_MODEL, "has_key": bool(GEMINI_API_KEY)}


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    t0 = time.time()

    user_msg = safe_text(req.message)
    if not user_msg:
        raise HTTPException(status_code=400, detail="Empty message.")

    # Clean history
    cleaned_history: List[Dict[str, str]] = []
    for item in (req.history or [])[-20:]:
        role = str(item.get("role", "")).strip()
        content = safe_text(str(item.get("content", "")))
        if role in ("user", "assistant") and content:
            cleaned_history.append({"role": role, "content": content})

    portfolio = load_portfolio()
    system_prompt = build_system_prompt(portfolio)
    prompt = build_prompt(system_prompt, cleaned_history, user_msg)

    if not GEMINI_API_KEY:
        # Demo mode (no key set)
        reply = (
            "I’m running in demo mode (GEMINI_API_KEY not set). "
            "Ask me about my projects, skills, experience, education, or links."
        )
        return ChatResponse(reply=reply, model="demo", latency_ms=int((time.time() - t0) * 1000))

    # Gemini REST endpoint: models.generateContent :contentReference[oaicite:3]{index=3}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
    headers = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY,
    }

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": prompt}
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.6,
            "maxOutputTokens": 220
        }
    }

    try:
        r = requests.post(url, headers=headers, json=payload, timeout=REQUEST_TIMEOUT_S)
    except requests.Timeout:
        raise HTTPException(status_code=504, detail="Gemini timeout. Try again.")
    except requests.RequestException as e:
        raise HTTPException(status_code=502, detail=f"Upstream error: {e}")

    if r.status_code >= 400:
        # show upstream error for debugging
        raise HTTPException(status_code=r.status_code, detail=r.text)

    data = r.json()

    # Parse response safely
    reply_text: Optional[str] = None
    try:
        # candidates[0].content.parts[0].text
        reply_text = data["candidates"][0]["content"]["parts"][0].get("text")
    except Exception:
        reply_text = None

    reply = clamp(strip_html(reply_text or ""), 700)
    if not reply:
        reply = "Sorry — I couldn’t generate a reply. Please ask about my portfolio items."

    latency = int((time.time() - t0) * 1000)
    return ChatResponse(reply=reply, model=GEMINI_MODEL, latency_ms=latency)
