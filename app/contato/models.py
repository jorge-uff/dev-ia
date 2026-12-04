from datetime import datetime, timezone

from app.extensions import db


class Mensagem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(254), nullable=False)
    assunto = db.Column(db.String(150), nullable=False)
    texto = db.Column(db.Text, nullable=False)
    criado_em = db.Column(db.DateTime, nullable=False,
                          default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))
