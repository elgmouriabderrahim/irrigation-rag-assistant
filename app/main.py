from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.routes import auth, history, query
from app.db import models  # noqa: F401  (registers the tables)
from app.db.database import Base, engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title="Irrigation RAG Assistant", lifespan=lifespan)
app.include_router(auth.router)
app.include_router(query.router)
app.include_router(history.router)
