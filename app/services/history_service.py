from sqlalchemy.orm import Session

from app.db.models import Query


def save(db: Session, user_id: int, question: str, answer: str) -> Query:
    item = Query(user_id=user_id, question=question, answer=answer)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


