import os

import jinja2
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for

load_dotenv()

from config import Config, db
from forms import FormContato, FormUsuario
from models import Curso, Livro, Usuario
from models.usuario import Perfil

load_dotenv()
app = Flask(__name__)
app.jinja_env.undefined = jinja2.StrictUndefined
# app.secret_key = os.getenv('secret_key')

# Puxa o SECRET_KEY e a URL do banco diretamente da classe Config
app.config.from_object(Config)

# Inicializa o banco de dados no app
db.init_app(app)

# Criar o banco de dados se não existir e se existir não faz nada
# CREATE TABLE IF NOT EXISTS
# Não atualiza tabelas
with app.app_context():
    db.create_all()


@app.route('/')
def home():
    return render_template('index.html')

# Rota para exibir o perfil do usuário
@app.get('/usuario/<int:id>')
def perfil_usuario(id):
    # Busca o usuário pelo ID (ex: 5)
    usuario = Usuario.query.get_or_404(id)
    return render_template('usuario/perfil.html', usuario=usuario)

@app.route('/cursos')
def listar_cursos():
    # Busca todos os cursos disponíveis
    todos_os_cursos = Curso.query.all()
    return render_template('cursos.html', cursos=todos_os_cursos)

# Create
@app.route('/usuarios', methods=['GET', 'POST'])
def criar_usuario():
    form = FormUsuario()
    # Substitui o "if request.method == 'POST'" e já valida os campos automaticamente
    if form.validate_on_submit():
        # Acessa os dados validados do formulário
        nome = form.nome.data
        email = form.email.data

        try:
            novo_usuario = Usuario(nome=nome, email=email)
            db.session.add(novo_usuario)
            db.session.commit()
            flash(f'Usuário {nome} criado com sucesso!', 'success')
        except Exception as e:
            db.session.rollback()
            # Envia mensagem de erro caso o e-mail já exista (Regra Unique do Banco)
            flash('Erro ao criar usuário. Este e-mail já está cadastrado.', 'danger')
        return redirect(url_for('listar_usuarios'))

# delete, metodo GET para facilitar teste, mas o ideal seria usar DELETE
@app.route('/usuarios/<int:id>/deletar', methods=['GET'])
def deletar_usuario(id):
    usuario = Usuario.query.get_or_404(id) # Busca o usuário pelo ID ou retorna 404 se não encontrado
    nome_usuario = usuario.nome

    db.session.delete(usuario)
    db.session.commit()

    flash(f'O usuário {nome_usuario} foi excluído com sucesso.', 'success')
    return redirect(url_for('listar_usuarios'))

# EDTIAR
@app.route('/usuarios/<int:id>/editar', methods=['GET', 'POST'])
def atualizar_usuario(id):
    # Busca o usuário pelo ID ou retorna erro 404 se não existir
    usuario = Usuario.query.get_or_404(id)

    if request.method == 'POST':
        usuario.nome = request.form.get('nome')
        usuario.email = request.form.get('email')

        try:
            db.session.commit()
            flash('Usuário atualizado com sucesso!', 'success')
            # Após salvar, redireciona de volta para a lista global de usuários
            return redirect(url_for('listar_usuarios'))
        except Exception as e:
            db.session.rollback()
            # Se o e-mail já existir no banco, exibe o erro e mantém o usuário na mesma página
            flash('Erro ao atualizar. O e-mail informado já pertence a outro usuário.', 'danger')
            return redirect(url_for('atualizar_usuario', id=id))

    # Se for um acesso GET à página
    return render_template('usuario/editar.html', usuario=usuario)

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

@app.post('/login2')
def login2():
    email = request.form.get('email')
    senha = request.form.get('senha')
    return f"login2 recebeu: {email}, {senha}"

@app.route('/contato', methods=['GET', 'POST'])
def contato():
    form = FormContato()
    # Substitui o "if request.method == 'POST'" e já valida os campos automaticamente
    if form.validate_on_submit():
        # Acessa os dados validados do formulário
        nome = form.nome.data
        email = form.email.data
        mensagem = form.mensagem.data
        return render_template('contato_resultado.html', nome=nome, email=email, mensagem=mensagem)

    # Passamos o objeto 'form' para o HTML renderizá-lo
    return render_template('contato.html', form=form)



@app.route('/cadastroLivro', methods=['GET', 'POST'])
def cadastro_livro():
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        autor = request.form.get('autor')
        ano_str = request.form.get('ano')

        if not titulo or not autor or not ano_str:
            flash("Erro: Todos os campos são obrigatórios!", "danger")
            return redirect(url_for('cadastro_livro'))

        try:
            ano_inteiro = int(ano_str)
            if ano_inteiro > 2026:
                flash(f"Erro: O ano {ano_inteiro} não pode ser maior que 2026.", "danger")
                return redirect(url_for('cadastro_livro'))
        except ValueError:
            flash("Erro: O ano deve ser um número válido.", "danger")
            return redirect(url_for('cadastro_livro'))

        flash(f"Sucesso! O livro '{titulo}' foi cadastrado.", "success")
        return redirect(url_for('cadastro_livro'))

    return render_template('cadastroLivro.html')


if __name__ == '__main__':
    app.run(debug=True)
