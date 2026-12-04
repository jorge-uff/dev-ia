from flask import render_template, request, redirect, url_for, flash, current_app
from sqlalchemy.exc import IntegrityError

from . import bp
from .models import ModeloIA
from .forms import ModeloForm
from app.extensions import db

@bp.route("/")
def index():
    modelos = ModeloIA.query.order_by(ModeloIA.nome).all()
    return render_template("modelos/index.html", modelos=modelos)

@bp.route("/novo", methods=["GET", "POST"])
def novo():
    form = ModeloForm()
    if form.validate_on_submit():
        try:
            modelo = ModeloIA(
                nome=form.nome.data,
                empresa=form.empresa.data,
                ponto_forte=form.ponto_forte.data,
                codigo_aberto=form.codigo_aberto.data,
                url_documentacao=form.url_documentacao.data or None
            )
            db.session.add(modelo)
            db.session.commit()
            current_app.logger.info(f"Modelo criado: {modelo.id} - {modelo.nome}")
            flash("Modelo criado com sucesso!", "success")
            return redirect(url_for("modelos.index"))
        except IntegrityError:
            db.session.rollback()
            current_app.logger.warning(f"Tentativa de criar modelo com nome duplicado: {form.nome.data}")
            form.nome.errors.append("Este nome de modelo já existe.")
    elif request.method == "POST":
        current_app.logger.warning(f"Form inválido ao criar modelo. Erros: {form.errors}")

    return render_template("modelos/form.html", form=form, titulo="Novo Modelo")

@bp.route("/<int:id>/editar", methods=["GET", "POST"])
def editar(id):
    modelo = ModeloIA.query.get_or_404(id)
    form = ModeloForm()

    if form.validate_on_submit():
        try:
            modelo.nome = form.nome.data
            modelo.empresa = form.empresa.data
            modelo.ponto_forte = form.ponto_forte.data
            modelo.codigo_aberto = form.codigo_aberto.data
            modelo.url_documentacao = form.url_documentacao.data or None
            db.session.commit()
            current_app.logger.info(f"Modelo editado: {modelo.id} - {modelo.nome}")
            flash("Modelo atualizado com sucesso!", "success")
            return redirect(url_for("modelos.index"))
        except IntegrityError:
            db.session.rollback()
            current_app.logger.warning(f"Tentativa de editar modelo com nome duplicado: {form.nome.data}")
            form.nome.errors.append("Este nome de modelo já existe.")
    elif request.method == "GET":
        form.nome.data = modelo.nome
        form.empresa.data = modelo.empresa
        form.ponto_forte.data = modelo.ponto_forte
        form.codigo_aberto.data = modelo.codigo_aberto
        form.url_documentacao.data = modelo.url_documentacao
    elif request.method == "POST":
        current_app.logger.warning(f"Form inválido ao editar modelo {id}. Erros: {form.errors}")

    return render_template("modelos/form.html", form=form, titulo="Editar Modelo", modelo=modelo)

@bp.route("/<int:id>/excluir", methods=["POST"])
def excluir(id):
    modelo = ModeloIA.query.get_or_404(id)
    nome = modelo.nome
    db.session.delete(modelo)
    db.session.commit()
    current_app.logger.info(f"Modelo excluído: {id} - {nome}")
    flash("Modelo excluído com sucesso!", "success")
    return redirect(url_for("modelos.index"))
