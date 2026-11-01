from enum import Enum

from config import db


class Modalidades(Enum):
    ensino = "ensino"
    pesquisa = "pesquisa"
    extensao = "extensao"

    @property
    def label(self):
        return {"ensino": "Ensino", "pesquisa": "Pesquisa", "extensao": "Extensão"}[self.value]

class Resumo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    autor = db.Column(db.String(100), nullable=False)
    campus = db.Column(db.String(100), nullable=False)
    modalidade = db.Column(db.Enum(Modalidades), nullable=False)
    resumo = db.Column(db.String(800), nullable=False)

    def __str__(self):
        return f"'Título: {self.titulo}' | Autor: {self.autor} | Modalidade: {self.modalidade}"
