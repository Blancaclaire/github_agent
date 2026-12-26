# GitHub Agent

Agente local que consulta un repositorio de GitHub y propone un README mejorado. Está construido con [Strands Agents](https://strandsagents.com/), usa un modelo de [Ollama](https://ollama.com/) y accede a GitHub mediante el servidor MCP.

La rama `develop` está organizada como una aplicación Python modular. Su objetivo actual es **leer y analizar información de GitHub**, generar un borrador de README y mostrárselo al usuario; no modifica repositorios ni crea archivos.

## Cómo funciona

1. `github-agent propietario/nombre` recibe el repositorio desde la línea de comandos.
2. `config.py` carga la configuración y el token.
3. `agent.py` crea el modelo Ollama y combina el prompt del sistema con las herramientas.
4. `integrations/github_mcp.py` crea el cliente MCP de GitHub con un conjunto reducido de herramientas permitidas.
5. `tools/readme.py` aporta herramientas locales para generar y puntuar borradores.
6. El agente consulta el repositorio y muestra el resultado completo en la terminal.

Las herramientas MCP externas permitidas son `get_me`, `get_file_contents` y `search_repositories`. Las herramientas locales son `build_readme_draft` y `score_readme_draft`.

## Estructura principal

```text
github_agent/
├── pyproject.toml          # Dependencias y comando github-agent
├── uv.lock                 # Versiones resueltas del entorno
├── src/github_agent/
│   ├── __main__.py         # Entrada para python -m github_agent
│   ├── cli.py              # Argumentos y arranque de la aplicación
│   ├── agent.py            # Construcción del agente y carga del prompt
│   ├── config.py           # Variables de entorno y ajustes
│   ├── integrations/
│   │   └── github_mcp.py   # Cliente MCP de GitHub
│   ├── prompts/
│   │   └── system.md       # Instrucciones de comportamiento
│   └── tools/
│       ├── __init__.py     # Registro de herramientas locales
│       └── readme.py       # Generación y puntuación de README
└── tests/
    ├── test_agent.py
    └── test_readme_tools.py
```

## Requisitos

- Python 3.12 o superior.
- [uv](https://docs.astral.sh/uv/) para sincronizar y ejecutar el proyecto.
- Ollama ejecutándose localmente.
- Un token de GitHub.

Ejemplo de instalación de Ollama en Windows y descarga del modelo predeterminado:

```powershell
ollama pull llama3.2
```

## Configuración

Desde la raíz del proyecto, crea un archivo `.env`:

```dotenv
GITHUB_TOKEN=tu_token
```

El archivo `.env` está excluido por `.gitignore`; no lo subas al repositorio ni compartas el token.

Configuración disponible:

| Variable | Predeterminado | Uso |
|---|---|---|
| `GITHUB_TOKEN` | obligatorio | Autenticación con GitHub MCP |
| `GITHUB_MCP_URL` | `https://api.githubcopilot.com/mcp/readonly` | Endpoint MCP |
| `OLLAMA_HOST` | `http://localhost:11434` | Servidor Ollama |
| `OLLAMA_MODEL` | `llama3.2` | Modelo local |
| `OLLAMA_NUM_CTX` | `8192` | Tamaño de contexto |

También puedes usar variables de entorno del sistema en lugar de `.env`.

## Instalación y ejecución

```powershell
cd C:\Users\clara\Documents\AI_Proyects\github_agent
uv sync

# Comando instalado por pyproject.toml
uv run github-agent propietario/nombre

# Alternativa mediante el módulo
uv run python -m github_agent propietario/nombre
```

Ejemplo:

```powershell
uv run github-agent Blancaclaire/sneakers_agent_demo
```

Ollama debe estar iniciado antes de ejecutar el agente. El resultado generado debe revisarse antes de reutilizarlo.

## Pruebas

```powershell
uv run pytest -q
```

Las pruebas cubren el registro de herramientas locales y el comportamiento básico de generación y puntuación de README.

## Alcance y limitaciones

- El repositorio se pasa como argumento (`propietario/nombre`).
- GitHub MCP se configura con herramientas limitadas y el agente no escribe en GitHub.
- `score_readme_draft` es una heurística por palabras clave, no una evaluación semántica.
- `build_readme_draft` genera texto; no crea ni modifica archivos.
- El resultado depende de Ollama, disponibilidad de GitHub MCP y permisos del token.

