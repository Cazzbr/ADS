from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, TextAreaField
from wtforms.validators import DataRequired, Email


class FormContato(FlaskForm):
    nome = StringField('Nome:', validators=[
        DataRequired(message="Por favor, preencha o seu nome.")
    ])
    email = StringField('E-mail:', validators=[
        DataRequired(message="O e-mail é obrigatório."),
        Email(message="Insira um e-mail com formato válido.")
    ])
    mensagem = TextAreaField('Mensagem:', validators=[
        DataRequired(message="Por favor, escreva sua mensagem.")
    ])

    botao_enviar = SubmitField('Enviar')


class FormUsuario(FlaskForm):
    nome = StringField('Nome:', validators=[
        DataRequired(message="Por favor, preencha o seu nome.")
    ])
    email = StringField('E-mail:', validators=[
        DataRequired(message="O e-mail é obrigatório."),
        Email(message="Insira um e-mail com formato válido.")
    ])
    botao_enviar = SubmitField('Enviar')
