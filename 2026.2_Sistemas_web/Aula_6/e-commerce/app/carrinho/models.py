from sqlalchemy import func

from app.extensions import db


class Cart(db.Model):
    __tablename__ = 'cart'
    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, server_default=func.now())
    items = db.relationship('CartItem', back_populates='cart', cascade='all, delete-orphan')


    def total(self):
        return sum(item.subtotal() for item in self.items)

class CartItem(db.Model):
    __tablename__ = 'cart_item'
    id = db.Column(db.Integer, primary_key=True)
    cart_id = db.Column(db.Integer, db.ForeignKey('cart.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)


    cart = db.relationship('Cart', back_populates='items')
    # relationship to Product by table name
    product = db.relationship('Product')


    def subtotal(self):
        return float(self.product.price) * self.quantity
