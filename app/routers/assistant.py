from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.assistant import AssistantRequest, AssistantResponse, AssistantStatus
from app.services.assistant import answer_question, configured

router = APIRouter(prefix="/assistant", tags=["AI Assistant"])


@router.get("/status", response_model=AssistantStatus)
def assistant_status():
    return AssistantStatus(configured=configured())


@router.post("/chat", response_model=AssistantResponse)
def chat(data: AssistantRequest, db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    return answer_question(db, user, data)
