from fastapi import FastAPI

from app.api.routes import auth, history, query

app = FastAPI(title="Irrigation RAG Assistant")
app.include_router(auth.router)
app.include_router(query.router)
app.include_router(history.router)
