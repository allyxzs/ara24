from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_env: str = "development"
    demo_mode: bool = True
    database_url: str = "sqlite:///./ara24.db"
    redis_url: str = "redis://localhost:6379/0"
    api_key: str = "change-me"
    llm_provider: str = "disabled"
    openai_api_key: str = ""
    openai_model: str = "gpt-4.1-mini"
    instagram_access_token: str = ""
    instagram_user_id: str = ""
    x_bearer_token: str = ""
    whatsapp_access_token: str = ""
    whatsapp_phone_number_id: str = ""
    tiktok_access_token: str = ""

settings = Settings()
