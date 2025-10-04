from pydantic import BaseSettings

class Settings(BaseSettings):
    google_api_key: str | None = None
    host: str = "0.0.0.0"
    port: int = 8000
    database_url: str | None = None
    tool_note_maker_url: str | None = None
    tool_flashcard_url: str | None = None
    tool_concept_url: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
