from datetime import datetime

from app.extensions import db

avaliacao_item = db.Table(
    "avaliacao_item",
    db.Column("avaliacao_id", db.Integer, db.ForeignKey("avaliacao.id"), primary_key=True),
    db.Column("item_id", db.Integer, db.ForeignKey("item_checklist.id"), primary_key=True),
)


class ItemChecklist(db.Model):
    __tablename__ = "item_checklist"

    id = db.Column(db.Integer, primary_key=True)
    ordem = db.Column(db.Integer, nullable=False, default=0)
    texto = db.Column(db.String(200), nullable=False)

    def __repr__(self):
        return f"<ItemChecklist {self.id} {self.texto!r}>"


class Avaliacao(db.Model):
    __tablename__ = "avaliacao"

    id = db.Column(db.Integer, primary_key=True)
    projeto = db.Column(db.String(100), nullable=False)
    percentual = db.Column(db.Integer, nullable=False, default=0)
    criado_em = db.Column(db.DateTime, default=datetime.now)
    itens = db.relationship(
        "ItemChecklist",
        secondary=avaliacao_item,
        order_by="ItemChecklist.ordem",
        backref="avaliacoes",
    )

    def __repr__(self):
        return f"<Avaliacao {self.id} {self.projeto!r} {self.percentual}%>"
