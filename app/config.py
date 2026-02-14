from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    database_url: str
    debug: bool = False
    
    # This tells Pydantic to read from a .env file if it exists
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()