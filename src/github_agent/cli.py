"""Punto de entrada por terminal."""

import argparse

from github_agent.agent import build_agent
from github_agent.config import load_settings
from github_agent.integrations.github_mcp import build_github_mcp_client


def main() -> None:
    parser = argparse.ArgumentParser(description="Sugerencias para un repositorio de GitHub")
    parser.add_argument("repo", help="propietario/nombre")
    args = parser.parse_args()

    settings = load_settings()
    # Strands abre y cierra la sesión MCP al pasarle el cliente como herramienta.
    agent = build_agent(settings, [build_github_mcp_client(settings)])
    try:
        agent(
            f"Lee el README.md de {args.repo} y después crea un borrador mejorado. "
            "Indica qué has cambiado y por qué."
        )
    finally:
        agent.cleanup()


if __name__ == "__main__":
    main()
