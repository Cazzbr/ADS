from flask import render_template, session

from app.carrinho.forms import RemoveCartItemForm, UpdateCartItemForm
from app.extensions import db

from . import carrinho_bp

# from . import carrinho_bp
from .models import Cart


def get_or_none_cart():
    cart_id = session.get('cart_id')
    if cart_id:
        return db.session.get(Cart, cart_id)
    return None

@carrinho_bp.route('/')
def view():
    cart = get_or_none_cart()
    form = UpdateCartItemForm()
    remove_form = RemoveCartItemForm()
    return render_template('carrinho/visualizar.html', cart=cart, form=form, remove_form=remove_form)
