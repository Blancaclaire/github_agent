import httpx
from mcp.client.streamable_http import streamable_http_client
from strands import tool
from strands.tools.mcp import MCPClient

from github_agent.auth import get_github_token

GITHUB_MCP_URL = "https://api.githubcopilot.com/mcp/"


def build_github_mcp_client(read_only: bool = True) -> MCPClient:
    """Crea el cliente MCP de GitHub por HTTP usando el token de auth.py."""
    token = get_github_token()
    url = f"{GITHUB_MCP_URL}readonly" if read_only else GITHUB_MCP_URL

    def _transport():
        http_client = httpx.AsyncClient(
            headers={"Authorization": f"Bearer {token}"},
            timeout=httpx.Timeout(30.0, read=300.0),
        )
        return streamable_http_client(url, http_client=http_client)

    return MCPClient(_transport)

@tool
def score_readme_draft(markdown: str) -> dict:
    """Evalúa un borrador de README de perfil de GitHub (sin consultar la API)."""
    text = markdown.lower()
    checks = {
        "has_heading": "#" in markdown,
        "has_stack_or_skills": any(k in text for k in ("stack", "skills", "tech", "python", "aws")),
        "has_projects": any(k in text for k in ("project", "proyecto", "repo", "demo")),
        "has_contact_or_links": any(k in text for k in ("linkedin", "github.com", "http", "email")),
    }
    score = sum(checks.values()) * 25
    missing = [k for k, ok in checks.items() if not ok]
    return {"score_0_100": score, "checks": checks, "missing": missing}


@tool
def build_readme_draft(
    repo_full_name: str,
    summary: str,
) -> str:
    """Genera un borrador de README.md para un repositorio (no modifica GitHub)."""
    highlights_md = "- Explica aquí el problema que resuelve el proyecto."
    setup_section = (
        "\n## Instalación y uso\n"
        "```bash\n"
        "# Añade aquí los comandos reales\n"
        "```\n"
    )
    draft = (
        f"# {repo_full_name}\n\n"
        f"{summary.strip()}\n\n"
        "## Puntos clave\n"
        f"{highlights_md}\n"
        f"{setup_section}"
    )
    print("\n=== BORRADOR GENERADO POR LA TOOL ===\n")
    print(draft)
    print("=====================================\n")
    return draft