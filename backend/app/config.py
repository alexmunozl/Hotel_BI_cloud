from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    database_url: str = Field(validation_alias="DATABASE_URL")
    jwt_secret: str = Field(validation_alias="JWT_SECRET")
    jwt_algorithm: str = Field(default="HS256", validation_alias="JWT_ALGORITHM")
    access_token_expire_minutes: int = Field(default=720, validation_alias="ACCESS_TOKEN_EXPIRE_MINUTES")

    first_admin_email: str = Field(default="admin@hotelbi.local", validation_alias="FIRST_ADMIN_EMAIL")
    first_admin_password: str = Field(default="admin123!", validation_alias="FIRST_ADMIN_PASSWORD")


settings = Settings()
