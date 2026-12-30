
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "RepoGuard AI"
    environment: str = "development"
    debug: bool = True

    huggingface_token: str | None = None
    github_token: str | None = None

    model_id: str = "Qwen/Qwen2.5-Coder-1.5B-Instruct"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
