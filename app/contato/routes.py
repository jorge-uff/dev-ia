from flask import current_app, flash, redirect, render_template, url_for

from app.extensions import db
from . import bp
from .forms import ContatoForm
from .models import Mensagem


@bp.route('/', methods=['GET', 'POST'])
def index():
    form = ContatoForm()
    if form.validate_on_submit():
        mensagem = Mensagem(nome=form.nome.data, email=form.email.data,
                            assunto=form.assunto.data, texto=form.texto.data)
        db.session.add(mensagem)
        db.session.commit()
        current_app.logger.info('Mensagem de contato criada (id=%s)', mensagem.id)
        flash('Mensagem enviada com sucesso!', 'success')
        return redirect(url_for('contato.index'))
    return render_template('contato/index.html', form=form)


@bp.route('/mensagens')
def mensagens():
    registros = db.session.scalars(db.select(Mensagem).order_by(Mensagem.criado_em.desc(), Mensagem.id.desc())).all()
    return render_template('contato/mensagens.html', mensagens=registros)
