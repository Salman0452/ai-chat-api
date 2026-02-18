from fastapi import FastAPI, HTTPException
from app.schemas import ChatRequest, ChatResponse
from app.validation import validate_input
from app.llm import call_llm

app = FastAPI()

@app.post("/chat", response_model = ChatResponse)
def chat(request: ChatRequest, user_id: str = "default_user"):
    try:
        validate_input(request.message)
        result = call_llm(user_id, request.message)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))