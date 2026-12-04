from datetime import datetime, timezone

from app.extensions import db

class ModeloIA(db.Model):
    __tablename__ = 'modelo_ia'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False, unique=True)
    empresa = db.Column(db.String(80), nullable=False)
    ponto_forte = db.Column(db.String(200), nullable=False)
    codigo_aberto = db.Column(db.String(20), nullable=False)
    url_documentacao = db.Column(db.String(200), nullable=True)
    criado_em = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc).replace(tzinfo=None))

    def __repr__(self):
        return f'<ModeloIA {self.nome}>'
