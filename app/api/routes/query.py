import logging

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.db.models import User
from app.schemas.query import QueryIn, QueryOut
from app.services import history_service, rag

router = APIRouter(tags=["rag"])


@router.post("/query", response_model=QueryOut)
def ask(data: QueryIn, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    try:
        answer = rag.answer_question(data.question)
    except Exception:
        logging.exception("RAG pipeline failed")
        raise HTTPException(503, "The assistant is unavailable, try again later")
    return history_service.save(db, user.id, data.question, answer)
