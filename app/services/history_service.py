from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.models import Query


def save(db: Session, user_id: int, question: str, answer: str) -> Query:
    item = Query(user_id=user_id, question=question, answer=answer)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def list_for_user(db: Session, user_id: int, skip: int = 0, limit: int = 10) -> list[Query]:
    stmt = select(Query).where(Query.user_id == user_id).order_by(Query.id.desc())
    return list(db.scalars(stmt.offset(skip).limit(limit)))


def get_for_user(db: Session, user_id: int, query_id: int) -> Query | None:
    return db.scalar(select(Query).where(Query.id == query_id, Query.user_id == user_id))
