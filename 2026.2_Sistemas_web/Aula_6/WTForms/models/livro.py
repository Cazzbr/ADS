from datetime import datetime
from config import db
from sqlalchemy.orm import validates

class Livro(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    titulo = db.Column(db.String(150), nullable=False)
    autor = db.Column(db.String(100), nullable=False)
    ano = db.Column(db.Integer, nullable=False)

    # regra de negócio: o ano do livro não pode ser maior que o ano atual
    @validates('ano')
    def validar_ano(self, chave, valor_ano):
        ano_atual = datetime.now().year # Pega o ano dinamicamente (ex: 2026)
        
        if valor_ano > ano_atual:
            raise ValueError(f"O ano do livro ({valor_ano}) não pode ser maior que o ano atual ({ano_atual}).")
        
        return valor_ano
    
    def __repr__(self):
        return f'<Livro {self.titulo}>'
    
    # Comparação entre objetos
    def __eq__(self, outro_livro):
        if not isinstance(outro_livro, Livro):
            return False
        return self.titulo == outro_livro.titulo and self.autor == outro_livro.autor