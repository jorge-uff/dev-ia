from flask import current_app, render_template, request

from app.extensions import db
from . import bp


@bp.app_errorhandler(404)
def nao_encontrado(erro):
    current_app.logger.warning('Erro 404: %s', request.path)
    return render_template('erros/404.html'), 404


@bp.app_errorhandler(500)
def erro_interno(erro):
    db.session.rollback()
    current_app.logger.error('Erro 500: %s', request.path)
    return render_template('erros/500.html'), 500
