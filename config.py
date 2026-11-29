"""Configuração central. Todos os segredos vêm de variáveis de ambiente."""
import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    # Chave usada para assinar sessões e tokens CSRF. Obrigatória em produção.
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-apenas-para-desenvolvimento")

    # URL de conexão: credenciais ficam fora do código.
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL", "sqlite:///clientes.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Verifica a conexão antes de usá-la e recicla conexões antigas (PostgreSQL/MySQL).
    SQLALCHEMY_ENGINE_OPTIONS = {"pool_pre_ping": True, "pool_recycle": 1800}

    # Cookies de sessão mais seguros.
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.environ.get("COOKIE_SECURE", "0") == "1"  # use 1 com HTTPS

    ITENS_POR_PAGINA = 10
