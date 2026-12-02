import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from google import genai

# تحميل متغيرات البيئة
load_dotenv()

# إعداد Gemini Client
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("GEMINI_API_KEY not found in .env")

gemini_client = genai.Client(api_key=api_key)
MODEL_NAME = "gemini-3.5-flash-lite"

# إنشاء تطبيق FastAPI
app = FastAPI()


# تعريف شكل البيانات المتوقعة من العميل
class QuestionRequest(BaseModel):
    question: str = Field(..., min_length=3, max_length=500)


# تعريف شكل البيانات التي نرجعها
class AnswerResponse(BaseModel):
    question: str
    answer: str
    model: str


@app.get("/")
def root():
    """الصفحة الرئيسية"""
    return {
        "message": "مرحباً بك في AI API!",
        "status": "running",
        "endpoints": ["/", "/ask"]
    }


@app.post("/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    """يستقبل سؤالاً، يرسله لـ Gemini، ويرجع الإجابة"""
    try:
        # استدعاء Gemini - async لأننا ننتظر رد من Google
        response = await gemini_client.aio.models.generate_content(
            model=MODEL_NAME,
            contents=request.question
        )
        
        return AnswerResponse(
            question=request.question,
            answer=response.text,
            model=MODEL_NAME
        )
    
    except Exception as e:
        # لو فشل الاتصال بـ Gemini، نرجع خطأ 502
        raise HTTPException(
            status_code=502,
            detail=f"Failed to get response from Gemini: {str(e)}"
        )