"""
Configurações da aplicação usando Pydantic Settings.
Carrega variáveis de ambiente do arquivo .env
"""
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Configurações da aplicação"""
    app_name: str = "FastAPI IA Demo"
    openai_api_key: str
    groq_api_key: str
    
    class Config:
        env_file = ".env"


@lru_cache
def get_settings() -> Settings:
    """
    Retorna a instância de Settings (cached).
    O decorator @lru_cache garante que as configurações
    sejam carregadas apenas uma vez.
    """
    return Settings()
