from fastapi import APIRouter
from schemas.chat_schema import ChatRequest, ChatResponse
from services.chat_service import generate_chat_reply

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/ask", response_model=ChatResponse)
def chat(data: ChatRequest):

    reply = generate_chat_reply(data.message)

    return ChatResponse(reply=reply)
