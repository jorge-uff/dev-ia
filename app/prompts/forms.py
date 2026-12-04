from flask_wtf import FlaskForm
from wtforms import RadioField, SelectField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Length

LINGUAGENS = ["Python", "JavaScript", "Java", "C", "C#", "Outras"]
NIVEIS = ["Só o código", "Código comentado", "Passo a passo"]


def limpar(valor):
    return valor.strip() if valor else valor


class PromptForm(FlaskForm):
    linguagem = SelectField("Linguagem", choices=[(l, l) for l in LINGUAGENS])
    tarefa = TextAreaField(
        "Tarefa",
        filters=[limpar],
        validators=[
            DataRequired(message="Descreva a tarefa."),
            Length(min=5, max=300, message="A tarefa deve ter entre 5 e 300 caracteres."),
        ],
    )
    nivel_detalhe = RadioField(
        "Nível de detalhe",
        choices=[(n, n) for n in NIVEIS],
        default="Código comentado",
        validators=[DataRequired(message="Escolha o nível de detalhe.")],
    )
    submit = SubmitField("Gerar prompt")
