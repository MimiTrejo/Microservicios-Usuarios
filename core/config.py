from pydantic_settings import BaseSettings


class UserSettings(BaseSettings):
    SERVICE_NAME: str = "users-service"
    SERVICE_PORT: int = 8001

    APP_NAME: str = "Microservicio de Usuarios"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True



user_settings = UserSettings()

# Backwards compatibility
settings = user_settings
