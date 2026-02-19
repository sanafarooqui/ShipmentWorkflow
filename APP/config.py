from pydantic_settings import BaseSettings,SettingsConfigDict

_base_config = SettingsConfigDict(env_file = ".env",
                                  env_ignore_empty=True,
                                  extra="ignore",)

class DatabaseSettings(BaseSettings):
    POSTGRE_SERVER : str
    POSTGRE_USER : str
    POSTGRE_PASSWORD : str
    POSTGRE_DB  : str
    POSTGRE_PORT : int
    POSTGRE_URL : str

    model_config = _base_config
settings = DatabaseSettings()

class JWTSettings(BaseSettings):
    JWT_SECRET_KEY : str
    JWT_ALGORITHM : str

    model_config = _base_config
jwt_settings = JWTSettings()
    
