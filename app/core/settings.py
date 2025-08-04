from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "FastAPI"
    DOCS_URL: str | None = None
    REDOC_URL: str | None = None
    OPENAPI_URL: str = "/openapi.json"
    SCALAR_URL: str = "/scalar"

    DB_NAME: str = "postgres"
    DB_USER: str = "postgres"
    DB_PASSWORD: str = "postgres"
    DB_HOST: str = "db"  # Use Docker service name instead of localhost
    DB_PORT: int = 5432  # Use internal port, not exposed port

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Force Docker environment values
        if self.DB_HOST == "db":
            self.DB_PORT = 5432

    @property
    def DB_CONNECTION_STR(self) -> str:
        return f"postgresql://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()
