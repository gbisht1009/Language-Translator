from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from translator import translate
from dotenv import load_dotenv

# load_dotenv()  # loads .env so your API key is available

app = FastAPI(title="GenAI Translator API")

class TranslateRequest(BaseModel):
    text: str = Field(..., min_length=1)
    source_lang: str = Field(..., min_length=2)
    target_lang: str = Field(..., min_length=2)

class TranslateResponse(BaseModel):
    translation: str

@app.post("/translate", response_model=TranslateResponse)
async def translate_endpoint(req: TranslateRequest):
    try:
        out = translate(req.text, req.source_lang, req.target_lang)
        return TranslateResponse(translation=out)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))