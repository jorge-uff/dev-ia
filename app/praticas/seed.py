from app.extensions import db

from .models import ItemChecklist

ITENS = [
    "Entendi o que o código faz",
    "Testei o código",
    "Não expus dados sensíveis",
    "Passou por revisão",
]


def seed():
    """Insere os itens iniciais do checklist, só se a tabela estiver vazia."""
    if ItemChecklist.query.count() > 0:
        return
    for ordem, texto in enumerate(ITENS, start=1):
        db.session.add(ItemChecklist(ordem=ordem, texto=texto))
    db.session.commit()
