import re
from app.usuario.models import Usuario
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, EmailField
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError


CPF_REGEX = re.compile(r'^\d{3}\.\d{3}\.\d{3}-\d{2}$')

def validar_cpf(form, field):
    cpf = field.data or ''
    if not CPF_REGEX.match(cpf):
        raise ValidationError('Use o formato 000.000.000-00.')
    digitos = [int(c) for c in cpf if c.isdigit()]
    if len(set(digitos)) == 1:
        raise ValidationError('CPF inválido.')
    for i in (9, 10):  # 1º e 2º dígito verificador
        soma = sum(d * peso for d, peso in zip(digitos[:i], range(i + 1, 1, -1)))
        if (soma * 10) % 11 % 10 != digitos[i]:
            raise ValidationError('CPF inválido.')


class UsuarioForm(FlaskForm):
    nome = StringField('Nome do usuário', validators=[
        DataRequired(message='O nome do usuário é obrigatório.'),
        Length(min=2, max=100, message='O Nome do usuário deve ter entre 2 e 100 caracteres.')
    ])
    email = EmailField('E-mail (usado para login)', validators=[
        DataRequired(message='O e-mail é obrigatório.')
    ])
    cpf = StringField('CPF', validators=[
        DataRequired(message='O CPF é obrigatório.'),
        validar_cpf
    ])
    campus = StringField('Campus/Instituição', validators=[
        DataRequired(message='O Campus ou instituição é obrigatório.'),
        Length(min=2, max=100, message='O nome deve ter entre 2 e 100 caracteres.')
    ])
    senha = PasswordField('Senha',
        validators=[DataRequired(message='Digite uma senha.'),
            Length(min=8, message='A senha deve ter pelo menos 8 caracteres.')])
    senha_c = PasswordField('Confirmação da Senha',
        validators=[DataRequired(message='Digite uma senha.'),
            EqualTo('senha', message='As senhas não coincidem.')])
    submit = SubmitField('Cadastrar Usuário')


    def validate_email(self, field):
        if Usuario.query.filter_by(email=field.data).first():
            raise ValidationError('E-mail já cadastrado.')

    def validate_cpf(self, field):
        if Usuario.query.filter_by(cpf=field.data).first():
            raise ValidationError('CPF já cadastrado.')


class LoginForm(FlaskForm):
    email = EmailField('E-mail', validators=[
        DataRequired(message='Informe o e-mail.')])
    senha = PasswordField('Senha', validators=[
        DataRequired(message='Informe a senha.')])
    submit = SubmitField('Entrar')
