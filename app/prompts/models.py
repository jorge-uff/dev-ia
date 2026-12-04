from datetime import datetime, timezone

from app.extensions import db


class Tecnica(db.Model):
    """Técnica de engenharia de prompt exibida no accordion."""

    id = db.Column(db.Integer, primary_key=True)
    ordem = db.Column(db.Integer, nullable=False, default=0)
    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    exemplo = db.Column(db.Text, nullable=False)


class Prompt(db.Model):
    """Prompt gerado pelo usuário (histórico)."""

    id = db.Column(db.Integer, primary_key=True)
    linguagem = db.Column(db.String(50), nullable=False)
    tarefa = db.Column(db.String(300), nullable=False)
    nivel_detalhe = db.Column(db.String(20), nullable=False)
    texto_gerado = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False,
                          default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))
