from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db, login_manager


class Usuario(UserMixin, db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False, unique=True)
    cpf = db.Column(db.String(100), nullable=False, unique=True)
    campus = db.Column(db.String(100), nullable=False)
    senha_hash = db.Column(db.String(256), nullable=False)

    resumos = db.relationship('Resumo', back_populates='usuario', cascade='all, delete-orphan')

    def __str__(self):
        return f"'Nome: {self.nome}' | E-mail: {self.email} | cpf: {self.cpf}"

    def save(self):
        db.session.add(self)
        db.session.commit()
        return self

    def set_senha(self, senha):
        self.senha_hash = generate_password_hash(senha)

    def check_senha(self, senha):
        return check_password_hash(self.senha_hash, senha)

    @login_manager.user_loader
    def load_user(user_id):
            return db.session.get(Usuario, int(user_id))

    @classmethod
    def get_all(cls):
        return cls.query.all()

    @classmethod
    def get_by_id(cls, id):
        return cls.query.get_or_404(id)

    @classmethod
    def get_paginated(cls, page, per_page=5):
        return cls.query.order_by(cls.id).paginate(page=page, per_page=per_page, error_out=False)

    def delete(self):
        db.session.delete(self)
        db.session.commit()

    def __repr__(self):
        return f'<Usuario {self.nome}>'
