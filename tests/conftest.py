import pytest
from langchain_core.embeddings import DeterministicFakeEmbedding
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.database import Base


def session_factory(tmp_path):
    engine = create_engine(f"sqlite:///{tmp_path}/test.db", connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    yield sessionmaker(bind=engine)
    engine.dispose()


@pytest.fixture
def db(session_factory):
    with session_factory() as session:
        yield session


@pytest.fixture
def fake_embeddings():
    return DeterministicFakeEmbedding(size=32)
