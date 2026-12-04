from flask import current_app, flash, redirect, render_template, request, url_for

from app.extensions import db
from . import bp
from .forms import PromptForm
from .models import Prompt, Tecnica

INSTRUCAO_POR_NIVEL = {
    "Só o código": "Responda apenas com o código, sem explicações.",
    "Código comentado": "Responda com o código e inclua comentários em português.",
    "Passo a passo": (
        "Explique passo a passo o seu raciocínio e, depois, apresente o código "
        "com comentários em português."
    ),
}


def gerar_texto(linguagem, tarefa, nivel):
    """Monta o texto do prompt a partir dos dados do formulário."""
    if linguagem.strip().lower() == "outras":
        contexto = "Não tenho uma linguagem definida: escolha a mais adequada e diga qual escolheu."
    else:
        contexto = f"Estou usando {linguagem}."
    instrucao = INSTRUCAO_POR_NIVEL.get(nivel, INSTRUCAO_POR_NIVEL["Código comentado"])
    return f"{contexto} Crie um código para {tarefa.strip()}. {instrucao}"


@bp.route("/", methods=["GET", "POST"])
def index():
    form = PromptForm()
    if form.validate_on_submit():
        texto = gerar_texto(form.linguagem.data, form.tarefa.data, form.nivel_detalhe.data)
        prompt = Prompt(
            linguagem=form.linguagem.data,
            tarefa=form.tarefa.data,
            nivel_detalhe=form.nivel_detalhe.data,
            texto_gerado=texto,
        )
        db.session.add(prompt)
        db.session.commit()
        current_app.logger.info(
            "Prompt gerado (id=%s, linguagem=%s, tamanho=%d caracteres)",
            prompt.id, prompt.linguagem, len(texto),
        )
        flash("Prompt gerado e salvo no histórico!", "success")
        # Post/Redirect/Get: evita reenvio do formulário ao atualizar a página.
        return redirect(url_for("prompts.index", ultimo=prompt.id))

    if request.method == "POST":
        current_app.logger.warning("Formulário de prompt inválido: %s", form.errors)

    resultado = None
    ultimo = request.args.get("ultimo", type=int)
    if ultimo is not None:
        resultado = db.session.get(Prompt, ultimo)

    tecnicas = db.session.scalars(db.select(Tecnica).order_by(Tecnica.ordem, Tecnica.id)).all()
    return render_template("prompts/index.html", form=form, tecnicas=tecnicas, resultado=resultado)


@bp.route("/historico")
def historico():
    prompts = db.session.scalars(
        db.select(Prompt).order_by(Prompt.criado_em.desc(), Prompt.id.desc())
    ).all()
    return render_template("prompts/historico.html", prompts=prompts)


@bp.route("/<int:id>/excluir", methods=["POST"])
def excluir(id):
    prompt = db.get_or_404(Prompt, id)
    db.session.delete(prompt)
    db.session.commit()
    current_app.logger.info("Prompt excluído (id=%s)", id)
    flash("Prompt excluído.", "success")
    return redirect(url_for("prompts.historico"))
