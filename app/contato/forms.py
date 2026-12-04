from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length


def limpar(valor):
    return valor.strip() if valor else valor


class ContatoForm(FlaskForm):
    nome = StringField('Nome', filters=[limpar], validators=[DataRequired(), Length(max=100)])
    email = StringField('E-mail', filters=[limpar], validators=[DataRequired(), Email(message='Informe um e-mail válido.'), Length(max=254)])
    assunto = StringField('Assunto', filters=[limpar], validators=[DataRequired(), Length(max=150)])
    texto = TextAreaField('Mensagem', filters=[limpar], validators=[DataRequired(), Length(min=10, max=2000, message='A mensagem deve ter entre 10 e 2000 caracteres.')])
    submit = SubmitField('Enviar mensagem')
