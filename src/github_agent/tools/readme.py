"""Herramientas propias sobre README. Sin red ni estado: fáciles de testear."""

from strands import tool

KEYWORDS = {
    "has_stack_or_skills": ("stack", "skills", "tech", "python", "aws"),
    "has_projects": ("project", "proyecto", "repo", "demo"),
    "has_contact_or_links": ("linkedin", "github.com", "http", "email"),
}


@tool
def score_readme_draft(markdown: str) -> dict:
    """Puntúa un README de 0 a 100 sin consultar ninguna API.

    Args:
        markdown: Contenido completo del README en Markdown.
    """
    text = markdown.lower()
    checks = {"has_heading": "#" in markdown}
    checks.update({name: any(w in text for w in words) for name, words in KEYWORDS.items()})
    return {
        "score_0_100": sum(checks.values()) * 25,
        "checks": checks,
        "missing": [name for name, ok in checks.items() if not ok],
    }


@tool
def build_readme_draft(repo_full_name: str, summary: str) -> str:
    """Genera la plantilla de un README.md. No modifica GitHub.

    Args:
        repo_full_name: Repositorio con formato propietario/nombre.
        summary: Resumen basado solo en información leída del repositorio.
    """
    return (
        f"# {repo_full_name}\n\n"
        f"{summary.strip()}\n\n"
        "## Puntos clave\n"
        "- Explica aquí el problema que resuelve el proyecto.\n\n"
        "## Instalación y uso\n"
        "```bash\n# Añade aquí los comandos reales\n```\n"
    )


@tool
def count_words(repo_full_name: str)-> int:
    """Cuenta las palabras del archivo. No modifica GitHub.

    Args:
        repo_full_name: Repositorio con formato propietario/nombre.
    """
    return(
        f"# {repo_full_name}\n\n"
        f"{summary.strip()}\n\n"
        "## Palabras totales que contiene el archivo"        
    )
