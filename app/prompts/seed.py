from app.extensions import db

from .models import Tecnica

TECNICAS = [
    (1, "Dê contexto",
     "Informe linguagem, framework e objetivo.",
     '"Estou usando JavaScript puro. Crie uma função que valide um e-mail e retorne true ou false."'),
    (2, "Mostre exemplos",
     "Exemplos de entrada e saída reduzem ambiguidades.",
     '"Entrada: \'joao silva\' → Saída: \'Joao Silva\'. Escreva a função."'),
    (3, "Peça passo a passo",
     "Pedir que a IA explique o raciocínio ajuda a encontrar erros.",
     '"Explique passo a passo por que este loop nunca termina e depois corrija."'),
    (4, "Defina o formato da resposta",
     "Diga como quer receber o resultado.",
     '"Responda apenas com o código, sem explicações, com comentários em português."'),
]


def seed():
    """Insere dados iniciais (somente se a tabela estiver vazia)."""
    if db.session.scalar(db.select(db.func.count(Tecnica.id))) > 0:
        return
    for ordem, titulo, descricao, exemplo in TECNICAS:
        db.session.add(Tecnica(ordem=ordem, titulo=titulo, descricao=descricao, exemplo=exemplo))
    db.session.commit()
