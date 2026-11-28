
from config import db

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    corpo = db.Column(db.Text, nullable=False)
    
    # Criamos a Chave Estrangeira (FK) no banco de dados de verdade.
    # 'usuario.id' refere-se ao nome da TABELA (por padrão, minúsculo) e à coluna ID.
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)