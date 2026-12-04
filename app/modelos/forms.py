from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, URL, Optional

class ModeloForm(FlaskForm):
    nome = StringField('Nome do Modelo', validators=[
        DataRequired(message='Nome é obrigatório'),
        Length(min=2, max=80, message='Nome deve ter entre 2 e 80 caracteres')
    ])

    empresa = StringField('Empresa', validators=[
        DataRequired(message='Empresa é obrigatória'),
        Length(min=2, max=80, message='Empresa deve ter entre 2 e 80 caracteres')
    ])

    ponto_forte = TextAreaField('Ponto Forte', validators=[
        DataRequired(message='Ponto forte é obrigatório'),
        Length(min=5, max=200, message='Ponto forte deve ter entre 5 e 200 caracteres')
    ])

    codigo_aberto = SelectField('Código Aberto', choices=[
        ('Sim', 'Sim'),
        ('Não', 'Não'),
        ('Parcialmente', 'Parcialmente')
    ], validators=[DataRequired()])

    url_documentacao = StringField('URL da Documentação', validators=[
        Optional(),
        URL(message='URL inválida')
    ])

    submit = SubmitField('Salvar')
