from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "sqlite:///./local.db"
    jwt_secret: str = "change-me-please-use-a-long-random-secret"
    jwt_algorithm: str = "HS256"
    jwt_expire_minutes: int = 60
    chroma_host: str = "localhost"
    chroma_port: int = 8001
    collection_name: str = "irrigation"
    embedding_model: str = "intfloat/multilingual-e5-small"
    groq_api_key: str = ""
    llm_model: str = "openai/gpt-oss-20b"
    chunk_size: int = 1000
    chunk_overlap: int = 150
    top_k: int = 4


settings = Settings()
