from github_agent.tools.readme import build_readme_draft, score_readme_draft

#assert significa "esto tiene que ser verdad"

def test_texto_vacio_puntua_cero():
    assert score_readme_draft("")["score_0_100"] == 0


def test_readme_completo_puntua_cien():
    text = "# Demo\nStack: Python\nhttps://github.com/x/y"
    assert score_readme_draft(text)["missing"] == []


def test_borrador_incluye_nombre_y_resumen():
    draft = build_readme_draft("a/b", "  Resumen  ")
    assert draft.startswith("# a/b\n\nResumen\n")
