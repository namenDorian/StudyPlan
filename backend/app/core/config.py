from pydantic_settings import BaseSettings, SettingsConfigDict
class Settings(BaseSettings):
    app_name: str = "StudyPlan V2 API"
    environment: str = "development"
    database_url: str = "postgresql+psycopg://studyplan:studyplan@localhost:5432/studyplan"
    default_timezone: str = "Africa/Ouagadougou"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
settings = Settings()
