from flask import current_app, flash, redirect, render_template, url_for

from app.extensions import db

from . import bp
from .forms import ChecklistForm
from .models import Avaliacao, ItemChecklist


def _itens_ordenados():
    return ItemChecklist.query.order_by(ItemChecklist.ordem).all()


@bp.route("/", methods=["GET", "POST"])
def index():
    todos = _itens_ordenados()
    form = ChecklistForm()
    form.itens.choices = [(i.id, i.texto) for i in todos]

    if form.validate_on_submit():
        marcados = [i for i in todos if i.id in form.itens.data]
        percentual = round(len(marcados) / len(todos) * 100) if todos else 0

        avaliacao = Avaliacao(
            projeto=form.projeto.data.strip(),
            percentual=percentual,
            itens=marcados,
        )
        db.session.add(avaliacao)
        db.session.commit()
        current_app.logger.info(
            "Avaliação salva: id=%s projeto=%r percentual=%s%%",
            avaliacao.id, avaliacao.projeto, percentual,
        )

        if percentual == 100:
            flash(f'Avaliação de "{avaliacao.projeto}" salva: 100% concluído!', "success")
        else:
            flash(f'Avaliação de "{avaliacao.projeto}" salva: {percentual}% concluído.', "warning")
        return redirect(url_for("praticas.index"))

    if form.is_submitted():
        current_app.logger.warning("Checklist inválido: %s", form.errors)

    return render_template("praticas/index.html", form=form)


@bp.route("/historico")
def historico():
    avaliacoes = Avaliacao.query.order_by(Avaliacao.criado_em.desc(), Avaliacao.id.desc()).all()
    return render_template("praticas/historico.html", avaliacoes=avaliacoes)


@bp.route("/<int:id>")
def detalhe(id):
    avaliacao = db.get_or_404(Avaliacao, id)
    marcados_ids = {i.id for i in avaliacao.itens}
    itens = [(i, i.id in marcados_ids) for i in _itens_ordenados()]
    return render_template("praticas/detalhe.html", avaliacao=avaliacao, itens=itens)
