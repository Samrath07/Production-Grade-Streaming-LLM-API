from pathlib import Path
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parents[2]
ENV_FILE = BASE_DIR / ".env"


class Settings(BaseSettings):
    postgres_user: str = Field(validation_alias="POSTGRES_USER")
    postgres_password: str = Field(validation_alias="POSTGRES_PASSWORD")
    postgres_db: str = Field(validation_alias="POSTGRES_DB")
    postgres_port: int = Field(
        default=5433,
        validation_alias="POSTGRES_PORT",
    )
    jwt_secret: SecretStr = Field(
        validation_alias="JWT_SECRET",
        min_length=32,
    )
    jwt_algorithm: Literal["HS256"] = Field(
        default="HS256",
        validation_alias="ALGORITHM",
    )
    access_token_expire_minutes: int = Field(
        default=15,
        validation_alias="ACCESS_TOKEN_EXPIRE_MINUTES",
        gt=0,
        le=1440,
    )

    model_config = SettingsConfigDict(
        env_file=str(ENV_FILE),
        env_file_encoding="utf-8",
        extra="ignore",
        case_sensitive=False,
    )  


settings = Settings()
