from flask_wtf import FlaskForm
from wtforms import IntegerField, SubmitField
from wtforms.validators import DataRequired, NumberRange


class UpdateCartItemForm(FlaskForm):
    quantity = IntegerField('Quantidade', validators=[DataRequired(), NumberRange(min=0)])
    submit = SubmitField('Atualizar')


# Segurança contra CSRF
class RemoveCartItemForm(FlaskForm):
    submit = SubmitField('Remover')
