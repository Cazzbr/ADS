from config import db

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return f'<User {self.nome}>'
    # Adicionamos o relacionamento no Python 
    # 'Post' é o nome da classe alvo. 'backref' cria uma propriedade virtual chamada 'autor' no Post. 
    posts = db.relationship('Post', backref='autor', lazy=True) 
    # uselist=False transforma a relação em 1 para 1 
    perfil = db.relationship('Perfil', backref='usuario', uselist=False) 
    # Indica qual é a tabela intermediária usando o argumento 'secondary'
    cursos = db.relationship('Curso', secondary='matriculas', backref='usuarios')

class Perfil(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    biografia = db.Column(db.Text)
    foto_url = db.Column(db.String(255), nullable=True, default='default.jpg')
    
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), unique=True, nullable=False)