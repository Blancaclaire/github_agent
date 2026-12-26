"""Único sitio del proyecto que lee variables de entorno."""

import os
from dataclasses import dataclass, field

from dotenv import find_dotenv, load_dotenv


@dataclass(frozen=True)
class Settings:
    github_token: str = field(repr=False)  # repr=False: que no salga en logs
    github_mcp_url: str = "https://api.githubcopilot.com/mcp/readonly"
    ollama_host: str = "http://localhost:11434"
    ollama_model: str = "llama3.2"
    ollama_num_ctx: int = 8192


def load_settings() -> Settings:
    load_dotenv(find_dotenv(usecwd=True))
    token = os.getenv("GITHUB_TOKEN", "").strip()
    if not token:
        raise RuntimeError("Falta GITHUB_TOKEN. Copia .env.example a .env y rellénalo.")
    return Settings(
        github_token=token,
        github_mcp_url=os.getenv("GITHUB_MCP_URL", Settings.github_mcp_url),
        ollama_host=os.getenv("OLLAMA_HOST", Settings.ollama_host),
        ollama_model=os.getenv("OLLAMA_MODEL", Settings.ollama_model),
        ollama_num_ctx=int(os.getenv("OLLAMA_NUM_CTX", Settings.ollama_num_ctx)),
    )
