from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.database import get_db
from app.db.models import User
from app.schemas.query import QueryOut
from app.services import history_service

router = APIRouter(prefix="/history", tags=["history"])


@router.get("", response_model=list[QueryOut])
def history(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return history_service.list_for_user(db, user.id, skip, limit)


@router.get("/{query_id}", response_model=QueryOut)
def history_item(query_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    item = history_service.get_for_user(db, user.id, query_id)
    if item is None:
        raise HTTPException(404, "Question not found")
    return item
