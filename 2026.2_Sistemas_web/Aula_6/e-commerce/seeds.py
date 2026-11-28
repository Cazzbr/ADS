from app import create_app
from app.extensions import db
from app.produtos.models import Product




app = create_app()


with app.app_context():
    db.create_all()
    if not Product.query.first():
        p1 = Product(name='Camisa', description='Camisa confortável', price=49.9, stock=10)
        p2 = Product(name='Calça', description='Calça jeans', price=99.9, stock=5)
        p3 = Product(name='Tênis', description='Tênis de corrida', price=199.9, stock=3)
        db.session.add_all([p1, p2, p3])
        db.session.commit()
        print('Dados iniciais criados.')
    else:
        print('Banco já contém dados.')
