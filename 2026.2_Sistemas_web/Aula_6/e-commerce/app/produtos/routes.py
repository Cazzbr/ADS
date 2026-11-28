from flask import flash, redirect, render_template, session, url_for

from app.carrinho.models import Cart, CartItem
from app.extensions import db
from app.produtos.forms import AddToCartForm
from app.produtos.models import Product

from . import products_bp


@products_bp.route('/')
def index():
    products = Product.query.all()
    return render_template('produtos/index.html', products=products)


@products_bp.route('/<int:product_id>/', methods=['GET', 'POST'])
def detail(product_id):
    product = db.get_or_404(Product, product_id)
    form = AddToCartForm()


    if form.validate_on_submit():
        qty = form.quantity.data
        if qty > product.stock:
            form.quantity.errors.append('Quantidade maior que o estoque disponível.')
        else:
            cart_id = session.get('cart_id')
            if cart_id:
                cart = db.session.get(Cart, cart_id)
            else:
                cart = Cart()
                db.session.add(cart)
                db.session.commit()
                session['cart_id'] = cart.id


            # Busca se o item já existe neste carrinho
            item = CartItem.query.filter_by(cart_id=cart.id, product_id=product.id).first()
            if item:
                item.quantity += qty
            else:
                item = CartItem(cart_id=cart.id, product_id=product.id, quantity=qty)
                db.session.add(item)


            db.session.commit()
            flash('Produto adicionado ao carrinho com sucesso.', 'success')
            return redirect(url_for('carrinho.view', cart_id=cart.id))


    return render_template('produtos/detail.html', product=product, form=form)
