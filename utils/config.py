from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    QLOO_API_KEY: str
    # GOOGLE_PLACES_API_KEY: str
    GEMINI_API_KEY: str
    CLAUDE_API_KEY: str
    LOG_LEVEL: str = "INFO"
    
    class Config:
        env_file = ".env"
        extra = "ignore"

# Global settings instance
settings = Settings()