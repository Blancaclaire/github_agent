import os
from strands import Agent
from strands.models.ollama import OllamaModel

from github_agent.tools import (
    build_github_mcp_client,
    build_readme_draft,
    score_readme_draft,
)

SYSTEM_PROMPT = """Eres un asistente para mejorar perfiles y repositorios de GitHub.
Reglas:
- Si necesitas datos reales de un repositorio, usa las herramientas de GitHub MCP (`get_file_contents`, `get_me`, `search_repositories`).
- Para puntuar un README existente, usa `score_readme_draft`.
- Para crear o redactar un borrador de README de un repositorio, usa `build_readme_draft` (no modifica GitHub).
- No inventes funcionalidades ni tecnologías que no hayas visto en la respuesta de la herramienta o en el mensaje del usuario."""

WANTED_MCP_TOOLS = {"get_me", "get_file_contents", "search_repositories"}


def create_ollama_model() -> OllamaModel:
    model_id = os.getenv("OLLAMA_MODEL", "llama3.2")
    return OllamaModel(host="http://localhost:11434", model_id=model_id)


def get_tool_name(tool_obj) -> str:
    # Busca el nombre de la tool sin importar si el SDK usa `tool_name` o `name`.
    return getattr(tool_obj, "tool_name", getattr(tool_obj, "name", ""))


def get_filtered_mcp_tools(mcp_client) -> list:
    all_tools = mcp_client.list_tools_sync()
    filtered = []
    for tool_obj in all_tools:
        if get_tool_name(tool_obj) in WANTED_MCP_TOOLS:
            filtered.append(tool_obj)
    return filtered


def run_with_mcp(mcp_client, model: OllamaModel, prompt: str) -> None:
    #  abre la sesión MCP y la cierra al terminar.
    with mcp_client:
        mcp_tools = get_filtered_mcp_tools(mcp_client)
        all_tools = mcp_tools + [score_readme_draft, build_readme_draft]

        agent = Agent(
            model=model,
            tools=all_tools,
            system_prompt=SYSTEM_PROMPT,
        )
        agent(prompt)


def main() -> None:
    model = create_ollama_model()
    github_mcp = build_github_mcp_client(read_only=True)

    prompt = (
        "Crea un borrador de README para mi repositorio Blancaclaire/sneakers_agent_demo. "
        "Paso 1: llama a get_file_contents sobre Blancaclaire/sneakers_agent_demo (README.md). Paso 2: solo después, llama a build_readme_draft resumiendo lo que viste. No escribas bloques de código Python inventados."
    )

    run_with_mcp(github_mcp, model, prompt)


if __name__ == "__main__":
    main()