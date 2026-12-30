from fastapi import FastAPI

from app.api.routes import auth

app = FastAPI(title="Irrigation RAG Assistant")
app.include_router(auth.router)
