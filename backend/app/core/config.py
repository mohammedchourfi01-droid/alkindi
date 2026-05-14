from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    project_name: str = "SoukFlow"
    environment: str = "development"
    secret_key: str = "change_me"
    access_token_expire_minutes: int = 120
    database_url: str

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
