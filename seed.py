"""Popula o banco com os dados iniciais de cada blueprint.

Uso: python seed.py
"""
from app import create_app
from app.contato.seed import seed as seed_contato
from app.modelos.seed import seed as seed_modelos
from app.praticas.seed import seed as seed_praticas
from app.prompts.seed import seed as seed_prompts

app = create_app()

with app.app_context():
    for nome, funcao in [
        ("modelos", seed_modelos),
        ("prompts", seed_prompts),
        ("praticas", seed_praticas),
        ("contato", seed_contato),
    ]:
        funcao()
        app.logger.info("Seed de '%s' executado", nome)
