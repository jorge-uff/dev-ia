from flask_wtf import FlaskForm
from wtforms import SelectMultipleField, StringField, SubmitField, widgets
from wtforms.validators import DataRequired, Length


class ChecklistForm(FlaskForm):
    projeto = StringField(
        "Nome do projeto",
        validators=[
            DataRequired(message="Informe o nome do projeto."),
            Length(max=100, message="Use no máximo 100 caracteres."),
        ],
    )
    itens = SelectMultipleField(
        "Itens do checklist",
        coerce=int,
        widget=widgets.ListWidget(prefix_label=False),
        option_widget=widgets.CheckboxInput(),
    )
    submit = SubmitField("Salvar avaliação")
