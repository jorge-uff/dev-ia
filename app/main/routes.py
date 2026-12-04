from flask import render_template

from . import bp

CARDS = [
    {
        "titulo": "Comparativo de Modelos",
        "texto": "Veja os pontos fortes dos principais modelos de IA para tarefas de código.",
        "botao": "Ver comparativo",
        "endpoint": "modelos.index",
    },
    {
        "titulo": "Engenharia de Prompt",
        "texto": "Técnicas práticas para obter código melhor da IA.",
        "botao": "Ver técnicas",
        "endpoint": "prompts.index",
    },
    {
        "titulo": "Boas Práticas e Ética",
        "texto": "Como integrar IA ao ciclo de vida do software com segurança.",
        "botao": "Ver práticas",
        "endpoint": "praticas.index",
    },
    {
        "titulo": "Contato",
        "texto": "Sugira conteúdos, novos modelos ou reporte um problema no site.",
        "botao": "Fale conosco",
        "endpoint": "contato.index",
    },
]


@bp.route("/")
def index():
    return render_template("main/index.html", cards=CARDS)
