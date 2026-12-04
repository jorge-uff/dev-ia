from .models import ModeloIA
from app.extensions import db

def seed():
    """Insere dados iniciais (somente se a tabela estiver vazia)."""
    if ModeloIA.query.first() is not None:
        return

    modelos = [
        ModeloIA(
            nome="GPT-4",
            empresa="OpenAI",
            ponto_forte="Excelente em raciocínio complexo, geração de código e compreensão contextual profunda",
            codigo_aberto="Não",
            url_documentacao="https://platform.openai.com/docs"
        ),
        ModeloIA(
            nome="Claude",
            empresa="Anthropic",
            ponto_forte="Segurança robusta, instruções claras, trabalha bem com documentação técnica",
            codigo_aberto="Não",
            url_documentacao="https://docs.anthropic.com"
        ),
        ModeloIA(
            nome="Gemini",
            empresa="Google",
            ponto_forte="Integração com Google Workspace, processamento de imagens e multimodal",
            codigo_aberto="Não",
            url_documentacao="https://ai.google.dev/docs"
        ),
        ModeloIA(
            nome="Llama 2",
            empresa="Meta",
            ponto_forte="Código aberto, bom equilíbrio entre performance e tamanho",
            codigo_aberto="Sim",
            url_documentacao="https://llama.meta.com"
        ),
        ModeloIA(
            nome="Mistral",
            empresa="Mistral AI",
            ponto_forte="Eficiente, rápido, otimizado para dispositivos edge",
            codigo_aberto="Parcialmente",
            url_documentacao="https://docs.mistral.ai"
        ),
    ]

    for modelo in modelos:
        db.session.add(modelo)

    db.session.commit()
