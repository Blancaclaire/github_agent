import os
from dotenv import load_dotenv

# Carga variables desde un archivo .env si existe (no pisa las ya definidas en el sistema)
load_dotenv()


def get_github_token() -> str:
    """Obtiene el token de GitHub desde .env o entorno (modo práctica local)."""
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if not token:
        raise RuntimeError(
            "Falta GITHUB_TOKEN. Añádelo a tu .env (y asegúrate de que .env esté en .gitignore)."
        )
    return token