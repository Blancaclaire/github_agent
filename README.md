# github_agent - MVP introductorio

## Alcance de esta rama

Esta rama (`feature_mpv`) es un **producto minimo viable (MVP) introductorio para aprender y probar la creacion de un agente**. Su objetivo no es ser una herramienta completa de gestion de GitHub, sino mostrar una primera integracion entre:

- un agente construido con Strands Agents;
- un modelo local ejecutado con Ollama;
- herramientas locales de Python;
- el servidor GitHub MCP;
- la API de GitHub a traves de ese servidor MCP.

El programa actual:

1. crea un modelo Ollama;
2. crea un cliente MCP de GitHub en modo solo lectura;
3. filtra las herramientas MCP a `get_me`, `get_file_contents` y `search_repositories`;
4. pasa al agente esas herramientas y las herramientas locales `build_readme_draft` y `score_readme_draft`;
5. envia una instruccion fija para consultar el repositorio `Blancaclaire/sneakers_agent_demo`;
6. solicita a `build_readme_draft` la generacion de un borrador, sin modificar GitHub.

Este MVP es deliberadamente sencillo: el repositorio objetivo y la peticion estan codificados en `main.py`, no existe una interfaz interactiva ni hay persistencia de conversaciones. Tampoco esta implementado un flujo seguro y completo de escritura en GitHub: el cliente se construye con `read_only=True` y `build_readme_draft` solo genera texto en memoria y por consola.

## Que hace el agente

El agente recibe un prompt de sistema en espanol que le indica no inventar funcionalidades o tecnologias si no aparecen en los datos obtenidos de las herramientas o en el mensaje del usuario.

Las herramientas disponibles se agrupan asi:

- Herramientas remotas GitHub MCP:
  - `get_me`: obtiene datos del usuario autenticado.
  - `get_file_contents`: lee contenido de archivos de repositorios permitidos.
  - `search_repositories`: busca repositorios.
- Herramientas locales:
  - `build_readme_draft`: genera una estructura basica de README a partir del nombre del repositorio y un resumen.
  - `score_readme_draft`: aplica una puntuacion heuristica de hasta 100 puntos segun cuatro comprobaciones basicas.

La puntuacion local no representa calidad real de documentacion: es una demostracion basada en coincidencias simples de texto.

## Tecnologias y dependencias

### Herramientas externas

- **Python 3.12 o superior**: requerido por `requires-python = ">=3.12"`.
- **uv**: gestion de entornos, instalacion de dependencias y ejecucion del proyecto.
- **Ollama**: servidor local de modelos y cliente Ollama usado por Strands.
- **Acceso a GitHub MCP**: el cliente se conecta a `https://api.githubcopilot.com/mcp/`.
- **Token de GitHub**: se lee de `GITHUB_TOKEN` y se envia al servidor MCP.

### Dependencias Python declaradas

En `pyproject.toml` hay dos grupos principales:

- `strands-agents[ollama]>=1.71.0`: SDK de Strands Agents y soporte Ollama.
- `python-dotenv>=1.0.0`: carga de variables desde `.env`.

El SDK y sus dependencias tambien pueden proporcionar, entre otros, paquetes usados indirectamente por el proyecto:

- `mcp`: transporte y tipos del protocolo MCP.
- `httpx`: transporte HTTP asincrono.
- las dependencias transitivas necesarias para Ollama y el propio Strands SDK.

No conviene instalar los paquetes MCP, HTTP o Strands por separado si `uv` ya puede resolver las dependencias declaradas; `uv sync` o `uv lock` actualizara el entorno a partir de `pyproject.toml` y `uv.lock`.

## Requisitos previos

### 1. Instalar Python 3.12+

Comprueba la version disponible:

```powershell
py --list
py -3.12 --version
```

Si no tienes Python 3.12 o una version posterior, instalalo y asegurate de que `py` o `python` quedan disponibles en `PATH`.

### 2. Instalar uv

Con winget:

```powershell
winget install --id=astral-sh.uv -e
```

Alternativamente, usa el metodo de instalacion indicado por la documentacion oficial de uv para Windows. Cierra y vuelve a abrir la terminal despues de la instalacion y verifica:

```powershell
uv --version
```

### 3. Instalar y arrancar Ollama

Instala Ollama para Windows y arranca su servicio o aplicacion.

Comprueba que responde:

```powershell
ollama list
```

Descarga el modelo usado por defecto:

```powershell
ollama pull llama3.2
```

Puedes confirmar que Ollama esta escuchando en `http://localhost:11434` abriendo esa direccion en el navegador o comprobando el servicio desde terminal.

Para usar otro modelo ya descargado:

```powershell
$env:OLLAMA_MODEL="nombre-del-modelo"
```

Por ejemplo:

```powershell
$env:OLLAMA_MODEL="qwen3"
ollama pull qwen3
```

La variable solo afecta a la sesion actual de PowerShell. El MVP tiene `llama3.2` como valor por defecto.

### 4. Obtener y configurar un token de GitHub

Necesitas un token de GitHub con los permisos necesarios para la operacion y los repositorios que quieras consultar. Para una prueba local, crea un token siguiendo la configuracion de GitHub correspondiente a tu cuenta o organizacion y guardalo solo en tu equipo.

En la raiz del proyecto crea un archivo `.env`:

```dotenv
GITHUB_TOKEN=tu_token
```

El proyecto ya incluye `.env` en `.gitignore`, pero comprueba que nunca se anade al repositorio:

```powershell
git check-ignore -v .env
```

Si no quieres usar `.env`, puedes definir la variable en PowerShell:

```powershell
$env:GITHUB_TOKEN="tu_token"
```

No anadas el token a `pyproject.toml`, al codigo, a commits ni a capturas. Cuando termines una sesion compartida, revoca o rota el token segun las necesidades de seguridad.

## Instalacion del proyecto

Desde la raiz del repositorio:

```powershell
cd C:\Users\clara\Documents\AI_Proyects\github_agent
uv sync
```

`uv sync` crea o reutiliza el entorno virtual del proyecto y instala el paquete y las dependencias fijadas por `uv.lock`.

Si cambiaste `pyproject.toml` o quieres regenerar el lockfile:

```powershell
uv lock
uv sync
```

El proyecto requiere Python 3.12+; si uv no selecciona una version adecuada, puedes indicarla:

```powershell
uv python install 3.12
uv python pin 3.12
uv sync
```

## Ejecucion

Arranca Ollama antes de ejecutar el agente.

Desde la raiz del proyecto:

```powershell
uv run python src/github_agent/main.py
```

Alternativamente, el script declarado en `pyproject.toml` puede ejecutarse con:

```powershell
uv run github-agent
```

Nota: el entry point apunta a `github_agent.main:main`, que es el punto de entrada esperado para esta rama. El paquete instalado se importa como `github_agent`, no como `agent_2_0_0`.

### Comprobacion rapida de imports

```powershell
uv run python -c "import github_agent.main, github_agent.tools, github_agent.auth; print('Imports correctos')"
```

## Flujo interno de ejecucion

### `main.py`

- `create_ollama_model()` crea `OllamaModel` con el host local y el modelo indicado por `OLLAMA_MODEL`.
- `build_github_mcp_client(read_only=True)` solicita el token y construye el cliente MCP.
- `get_filtered_mcp_tools()` consulta las herramientas disponibles y conserva solo las tres nombres permitidos.
- `run_with_mcp()` abre el contexto MCP, combina herramientas remotas y locales y crea el `Agent`.
- `main()` contiene el prompt fijo del repositorio objetivo.

### `tools.py`

- `build_github_mcp_client()` usa HTTP streamable hacia GitHub MCP.
- `build_readme_draft()` genera texto Markdown basico y lo imprime.
- `score_readme_draft()` puntua aspectos estructurales basicos.

### `auth.py`

- `load_dotenv()` carga variables de `.env`.
- `get_github_token()` lee `GITHUB_TOKEN` y falla con un mensaje claro si no existe.

## Recomendaciones de uso seguro

- Mantener `read_only=True` para esta prueba.
- No ejecutar el proyecto con un token que tenga permisos innecesarios.
- No compartir `.env` ni el historial de terminal.
- Tener en cuenta que las herramientas MCP remotas dependen de la disponibilidad del servicio de GitHub y de los permisos reales del token.
- Revisar manualmente cualquier texto generado antes de usarlo en un repositorio.
- Esta rama no autentica de forma interactiva ni renueva credenciales; es un MVP local.

## Estructura del proyecto

```text
github_agent/
├── pyproject.toml
├── uv.lock
├── README.md
└── src/
    └── github_agent/
        ├── __init__.py
        ├── auth.py
        ├── main.py
        └── tools.py
```

## Problemas comunes

### `No module named 'github_agent'`

Ejecuta el proyecto desde la raiz y sincroniza el entorno:

```powershell
cd C:\Users\clara\Documents\AI_Proyects\github_agent
uv sync
uv run python -c "import github_agent; print(github_agent.__file__)"
```

Si el codigo muestra `agent_2_0_0`, hay imports antiguos que deben reemplazarse por `github_agent`.

### `No module named 'agent_2_0_0'`

Busca referencias antiguas:

```powershell
rg "agent_2_0_0" .
```

Los imports de esta rama deben usar `github_agent.tools`, `github_agent.auth`, etc.

### `Falta GITHUB_TOKEN`

Comprueba que existe `.env` en la raiz y que contiene:

```dotenv
GITHUB_TOKEN=...
```

Tambien puedes mostrar si la variable esta cargada en el proceso sin imprimir el secreto:

```powershell
if ($env:GITHUB_TOKEN) { "GITHUB_TOKEN configurado" } else { "GITHUB_TOKEN no configurado" }
```

Si el archivo `.env` existe pero no se carga, ejecuta desde la raiz del proyecto y comprueba que python-dotenv esta instalado:

```powershell
uv sync
uv run python -c "import dotenv; print('python-dotenv disponible')"
```

### Ollama no responde

Comprueba:

```powershell
ollama list
ollama ps
```

Arranca Ollama, instala el modelo solicitado y verifica que el modelo indicado por `OLLAMA_MODEL` existe:

```powershell
ollama pull llama3.2
```

### Error de herramientas o conexion MCP

- comprueba el token y que no haya expirado;
- comprueba tu conexion a Internet;
- confirma que tu cuenta o organizacion permite el acceso al servicio MCP usado;
- comprueba que el repositorio solicitado existe y que el token puede consultarlo;
- revisa el mensaje completo de error de terminal, ya que puede indicar permisos insuficientes o rechazo del servidor.

## Limitaciones conocidas del MVP

- El repositorio objetivo esta fijo en el codigo.
- No hay argumentos de linea de comandos ni chat interactivo.
- No hay evaluacion automatizada de respuestas.
- No hay memoria persistente entre ejecuciones.
- No hay circuitos de reintento, trazas detalladas ni configuracion avanzada.
- `score_readme_draft` es una heuristica, no una evaluacion semantica.
- `build_readme_draft` no crea ni modifica archivos en GitHub.
- El comportamiento depende de Ollama, GitHub MCP y permisos del token.

## Posibles siguientes pasos

Una vez entendido este MVP, los siguientes pasos naturales serian:

1. convertir el prompt fijo en argumentos o una interfaz interactiva;
2. separar configuracion, modelo y herramientas;
3. anadir pruebas unitarias para herramientas y autenticacion;
4. registrar y validar llamadas MCP;
5. ampliar el control de errores y reintentos;
6. añadir opciones de lectura segura de varios repositorios;
7. incorporar escritura de archivos mediante una autorizacion y revision humanas;
8. evaluar respuestas con casos de prueba antes de ampliar el agente.

Este proyecto es una base de introduccion: establece el patron basico de agente, modelo local y herramientas MCP, pero no pretende ser una solucion de produccion.
