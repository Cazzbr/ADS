from flask import Flask, render_template_string, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user
from werkzeug.security import generate_password_hash, check_password_hash


app = Flask(__name__)
app.config['SECRET_KEY'] = 'uma-chave-secreta-e-segura'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///usuarios.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False


db = SQLAlchemy(app)
# Cria uma instância do gerenciador de login
# valida se o cookie de sessão do usuário é válido e se o usuário está autenticado
login_manager = LoginManager(app)
login_manager.login_view = 'login'  # Redireciona para cá se tentar acessar página protegida
login_manager.login_message = "Por favor, faça o login para acessar esta página."


# 1. Modelo de Usuário (UserMixin adiciona propriedades como is_authenticated)
# O UserMixin fornece métodos e propriedades padrão que o Flask-Login espera que o modelo de usuário tenha,
# como is_authenticated, is_active, is_anonymous e get_id().
class User(UserMixin, db.Model):
    __tablename__ = 'users'


    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    # Tamanho 256 para armazenar o hash da senha, que é maior que a senha em si
    password = db.Column(db.String(256), nullable=False)


# Carrega usuário do Flask-Login
# executado sempre que o Flask-Login precisa obter o usuário logado a partir do ID armazenado na sessão
# O Flask-Login armazena o ID do usuário na sessão (em um cookie) quando o usuário faz login.
# current_user é uma proxy que representa o usuário atualmente logado.
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))




# --- TEMPLATES HTML (Usando strings para manter o exemplo em um único arquivo) ---
NAVBAR_FLASH = """
    <nav>
        <a href="{{ url_for('index') }}">Home</a> |
        {% if current_user.is_authenticated %}
            <span>Olá, {{ current_user.username }}!</span> |
            <a href="{{ url_for('dashboard') }}">Dashboard</a> |
            <a href="{{ url_for('logout') }}">Logout</a>
        {% else %}
            <a href="{{ url_for('login') }}">Login</a> |
            <a href="{{ url_for('register') }}">Registrar</a>
        {% endif %}
    </nav>
    {% with messages = get_flashed_messages() %}
      {% if messages %}
        <ul>{% for msg in messages %}<li>{{ msg }}</li>{% endfor %}</ul>
      {% endif %}
    {% endwith %}
    {% block content %}{% endblock %}
"""


# --- ROTAS ---


@app.route('/')
def index():
    return render_template_string(NAVBAR_FLASH + "<h1>Página Inicial</h1><p>Pública.</p>")


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        # Verifica se o usuário já existe
        if User.query.filter_by(username=username).first():
            flash('Este usuário já existe!')
            return redirect(url_for('register'))

        # Cria novo usuário com a senha criptografada (hash)
        hashed_password = generate_password_hash(password, method='scrypt')
        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()

        flash('Registro feito com sucesso! Faça o login.')
        return redirect(url_for('login'))

    return render_template_string(NAVBAR_FLASH + """
        <h1>Registrar</h1>
        <form method="POST">
            <input type="text" name="username" placeholder="Usuário"><br><br>
            <input type="password" name="password" placeholder="Senha"><br><br>
            <button type="submit">Cadastrar</button>
        </form>
    """)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()

        # Valida se o usuário existe e se a senha confere com o hash salvo
        if user and check_password_hash(user.password, password):
            login_user(user)
            flash('Login realizado com sucesso!')
            return redirect(url_for('dashboard'))
        else:
            flash('Usuário ou senha incorretos.')

    return render_template_string(NAVBAR_FLASH + """
        <h1>Login</h1>
        <form method="POST">
            <input type="text" name="username" placeholder="Usuário" required><br><br>
            <input type="password" name="password" placeholder="Senha" required><br><br>
            <button type="submit">Entrar</button>
        </form>
    """)


@app.route('/dashboard')
@login_required  # Protege a rota: só acessa quem estiver logado
def dashboard():
    return render_template_string(NAVBAR_FLASH + """
        <h1>Painel de Controle</h1>
        <p>Parabéns, você está em uma área restrita e segura!</p>
    """)


@app.route('/logout')
@login_required
def logout():
    # Destrói o cookie e limpa o identificador da sessão.
    logout_user()
    flash('Você saiu da sua conta.')
    return redirect(url_for('index'))


# Inicialização do Banco de Dados e App
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Cria o arquivo usuarios.db se ele não existir
    app.run(debug=True)
