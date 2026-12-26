from github_agent.agent import build_agent
from github_agent.config import Settings


def test_el_agente_registra_las_herramientas_locales():
    agent = build_agent(Settings(github_token="falso"), external_tools=[])
    assert set(agent.tool_names) == {"build_readme_draft", "score_readme_draft"}
