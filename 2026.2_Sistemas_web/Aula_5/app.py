import os

import jinja2
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

app = Flask(__name__)
app.jinja_env.undefined = jinja2.StrictUndefined
app.secret_key = os.getenv('secret_key')
# Caminho para o banco de dados SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)

# Criamos a tabela intermediária (não precisa ser uma classe de modelo), deve vir antes das demais
matriculas = db.Table('matriculas',
    db.Column('usuario_id', db.Integer, db.ForeignKey('usuario.id'), primary_key=True),
    db.Column('curso_id', db.Integer, db.ForeignKey('curso.id'), primary_key=True)
)


# Modelo do banco de dados
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    def __repr__(self):
        return f'<User {self.name}>'
# Criar o banco de dados se não existir e se existir não faz nada
# CREATE TABLE IF NOT EXISTS
# Não atualiza tabelas
with app.app_context():
    db.create_all()

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    corpo = db.Column(db.Text, nullable=False)

    # Criamos a Chave Estrangeira (FK) no banco de dados de verdade.
    # 'usuario.id' refere-se ao nome da TABELA (por padrão, minúsculo) e à coluna ID.
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)

class Perfil(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    biografia = db.Column(db.Text)

    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), unique=True, nullable=False)


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        senha = request.form.get('senha')
        if email == "admin@admin" and senha == "123":
            flash("Login realizado com sucesso!", "success")
            return redirect(url_for('home'))
        flash("Erro: Preencha todos os campos!", "danger")
        return redirect(url_for('login'))
    return render_template('login.html')


@app.route('/contato', methods=['GET', 'POST'])
def contato():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        mensagem = request.form.get('mensagem')
        return render_template('contato_resultado.html', name=name, email=email, mensagem=mensagem)
    return render_template('contato.html')


@app.route('/cadastro_livro', methods=['GET', 'POST'])
def cad_livro():
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        autor = request.form.get('autor')
        ano = request.form.get('ano')
        return render_template('cadastro_livro_resultado.html', titulo=titulo, autor=autor, ano=ano)
    return render_template('cadastro_livro.html')

@app.route('/usuarios', methods=['POST'])
def criar_usuario():
    name = request.form.get('name')
    email = request.form.get('email')
    if not name or not email:
        flash('Por favor, preencha todos os campos.', 'danger')
        return redirect(url_for('listar_usuarios'))
    try:
        novo_usuario = Usuario(name=name, email=email)
        db.session.add(novo_usuario)
        db.session.commit()
        flash(f'Usuário {name} criado com sucesso!', 'success')
    except Exception as e:
        db.session.rollback()
        # Envia mensagem de erro caso o e-mail já exista (Regra Unique do Banco)
        flash('Erro ao criar usuário. Este e-mail já está cadastrado.', 'danger')
    return redirect(url_for('listar_usuarios'))

# listar usuarios
@app.route('/usuarios', methods=['GET'])
def listar_usuarios():
    usuarios = Usuario.query.all()
    return render_template('usuarios/listar.html', usuarios=usuarios)


# delete, metodo GET para facilitar teste, mas o ideal seria usar DELETE
@app.route('/usuarios/<int:id>/deletar', methods=['GET'])
def deletar_usuario(id):
    usuario = Usuario.query.get_or_404(id) # Busca o usuário pelo ID ou retorna 404 se não encontrado
    name_usuario = usuario.name

    db.session.delete(usuario)
    db.session.commit()

    flash(f'O usuário {name_usuario} foi excluído com sucesso.', 'success')
    return redirect(url_for('listar_usuarios'))


@app.route('/usuarios/<int:id>/editar', methods=['GET', 'POST'])
def atualizar_usuario(id):
    # Busca o usuário pelo ID ou retorna erro 404 se não existir
    usuario = Usuario.query.get_or_404(id)

    if request.method == 'POST':
        usuario.name = request.form.get('name')
        usuario.email = request.form.get('email')

        try:
            db.session.commit()
            flash('Usuário atualizado com sucesso!', 'success')
            # Após salvar, redireciona de volta para a lista global de usuários
            return redirect(url_for('listar_usuarios'))
        except Exception as e:
            db.session.rollback()
            # Se o e-mail já existir, exibe o erro e mantém o usuário na mesma página
            flash('Erro ao atualizar. O e-mail informado já cadastrado.', 'danger')
            return redirect(url_for('atualizar_usuario', id=id))
    return render_template('usuario/editar.html', usuario=usuario)

@app.get('/usuario/<int:id>')
def perfil_usuario(id):
    # Busca o usuário pelo ID (ex: Mateus)
    usuario = Usuario.query.get_or_404(id)
    return render_template('usuario/perfil.html', usuario=usuario)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
