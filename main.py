from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List
from openai import OpenAI
from dotenv import load_dotenv
import os
import json

# ---- .env 読み込み
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

# ---- FastAPI アプリ
app = FastAPI(
    title="Maze Of Me Analyzer",
    description="思考ノードを解析して感情や意味を抽出するAPI",
    version="1.0.0",
)

# ---- CORS 設定
origins = [
    "http://localhost:5173",   # Vue dev server
    "http://127.0.0.1:5173",
    "http://localhost:8000",   # 将来的に SPA 側
    "http://127.0.0.1:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # テスト用
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---- リクエスト/レスポンス スキーマ
class AnalyzeRequest(BaseModel):
    text: str = Field(..., description="解析したい文章")

class EmotionScore(BaseModel):
    joy: float
    sadness: float
    anger: float
    fear: float
    surprise: float
    disgust: float
    neutral: float

class AnalyzeResponse(BaseModel):
    summary: str
    sentiment: str
    emotions: EmotionScore
    key_phrases: List[str]
    topics: List[str]
    action_suggestions: List[str]
    confidence: float

# ---- プロンプト
SYSTEM_PROMPT = """You are an analysis module for a journaling app.
Given Japanese text, output JSON strictly following this schema:
{
  "summary": "短い要約",
  "sentiment": "positive|negative|neutral|mixed",
  "emotions": {
    "joy": 0.0, "sadness": 0.0, "anger": 0.0,
    "fear": 0.0, "surprise": 0.0, "disgust": 0.0, "neutral": 0.0
  },
  "key_phrases": ["..."],
  "topics": ["..."],
  "action_suggestions": ["..."],
  "confidence": 0.0
}
Only return valid JSON. No explanations.
"""

USER_TEMPLATE = """テキスト:
{user_text}
"""

# ---- エンドポイント
@app.post("/analyze", response_model=AnalyzeResponse)
async def analyze(request: AnalyzeRequest):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            temperature=0.2,
            response_format={"type": "json_object"},  # JSON出力を強制
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": USER_TEMPLATE.format(user_text=request.text)},
            ],
        )

        content = response.choices[0].message.content
        parsed = json.loads(content)

        return AnalyzeResponse(**parsed)

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
async def root():
    return {"message": "Analyzer API is running"}
