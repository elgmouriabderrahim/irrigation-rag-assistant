from fastapi import FastAPI

from app.api.routes import auth, query

app = FastAPI(title="Irrigation RAG Assistant")
app.include_router(auth.router)
app.include_router(query.router)
