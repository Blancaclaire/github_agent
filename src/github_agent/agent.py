"""Ensambla el agente: modelo + prompt + herramientas."""

from importlib.resources import files #lee prompts/system.md

from strands import Agent
from strands.models.ollama import OllamaModel

from github_agent.config import Settings
from github_agent.tools import LOCAL_TOOLS


def load_system_prompt() -> str:
    return files("github_agent").joinpath("prompts/system.md").read_text(encoding="utf-8")


def build_agent(settings: Settings, external_tools: list) -> Agent:
    model = OllamaModel(
        host=settings.ollama_host,
        model_id=settings.ollama_model,
        options={"num_ctx": settings.ollama_num_ctx},
    )
    return Agent(
        model=model,
        system_prompt=load_system_prompt(),
        tools=[*external_tools, *LOCAL_TOOLS],
    )
