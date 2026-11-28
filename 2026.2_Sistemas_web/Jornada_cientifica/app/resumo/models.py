from enum import Enum

from app.extensions import db


class Modalidades(Enum):
    ensino = "ensino"
    pesquisa = "pesquisa"
    extensao = "extensao"

    @property
    def label(self):
        return {"ensino": "Ensino", "pesquisa": "Pesquisa", "extensao": "Extensão"}[self.value]

class StatusResumo(Enum):
    pendente = "pendente"
    aprovado = "aprovado"
    ajustes = "ajustes"

    @property
    def label(self):
        return {
            "pendente": "Pendente",
            "aprovado": "Aprovado",
            "ajustes": "Ajustes Necessários",
        }[self.value]



class Resumo(db.Model):
    __tablename__ = 'resumos'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    autor = db.Column(db.String(100), nullable=False)
    campus = db.Column(db.String(100), nullable=False)
    modalidade = db.Column(db.Enum(Modalidades), nullable=False)
    resumo = db.Column(db.String(800), nullable=False)
    status = db.Column(db.Enum(StatusResumo), nullable=False, default=StatusResumo.pendente)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'), nullable=False)

    usuario = db.relationship('Usuario', back_populates='resumos')

    def __str__(self):
        return f"'Título: {self.titulo}' | Autor: {self.autor} | Modalidade: {self.modalidade}"

    def save(self):
        db.session.add(self)
        db.session.commit()
        return self

    def update(self):
        db.session.commit()
        return self

    @classmethod
    def get_all(cls):
        return cls.query.all()

    @classmethod
    def get_by_usuario(cls, usuario_id):
        return cls.query.filter_by(usuario_id=usuario_id).order_by(cls.id).all()

    @classmethod
    def get_outros(cls, usuario_id):
        return cls.query.filter(cls.usuario_id != usuario_id).order_by(cls.id).all()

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
        return f'<Resumo {self.titulo}>'
