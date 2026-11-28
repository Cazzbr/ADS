from wtforms.fields.simple import TextAreaField

from app.resumo.models import Modalidades
from flask_wtf import FlaskForm
from wtforms import SelectField, StringField, SubmitField
from wtforms.validators import DataRequired, Length

class ResumoForm(FlaskForm):
    titulo = StringField('Título do trabalho', validators=[
        DataRequired(message='O título do trabalho é obrigatório.'),
        Length(min=2, max=100, message='O título deve ter entre 2 e 100 caracteres.')
    ])
    autor = StringField('Nome do Autor', validators=[
        DataRequired(message='O nome do autor é obrigatório.'),
        Length(min=2, max=100, message='O nome deve ter entre 2 e 100 caracteres.')
    ])
    campus = StringField('Campus/Instituição', validators=[
        DataRequired(message='O Campus ou instituição é obrigatório.'),
        Length(min=2, max=100, message='O nome deve ter entre 2 e 100 caracteres.')
    ])
    modalidade = SelectField('Modalidade',
        choices=[('', 'Selecione a modalidade')] + [(m.value, m.label) for m in Modalidades],
        validators=[DataRequired(message='Selecione uma modalidade.')])
    resumo = TextAreaField('Resumo', validators=[DataRequired(), Length(max=800)])

    submit = SubmitField('Cadastrar Resumo')
