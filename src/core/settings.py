from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    OPENAI_API_KEY: str
    MODEL: str
    SMITHERY_API_KEY: str

    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings()
