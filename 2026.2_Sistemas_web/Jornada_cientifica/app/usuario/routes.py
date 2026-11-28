from urllib.parse import urlsplit

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from app.usuario.forms import LoginForm, UsuarioForm
from app.usuario.models import Usuario

usuario_bp = Blueprint('usuarios', __name__, template_folder='templates')

@usuario_bp.route('/', methods=['GET', 'POST'])
def index():
    form = UsuarioForm()
    if form.validate_on_submit():
        novo_usuario = Usuario( nome=form.nome.data,
                                email=form.email.data,
                                cpf=form.cpf.data,
                                campus=form.campus.data)
        novo_usuario.set_senha(form.senha.data)
        novo_usuario.save()
        login_user(novo_usuario)
        flash(f'Bem-vindo(a), {novo_usuario.nome}', 'success')
        return _redirect_next()

    return render_template('usuario/index.html', form=form)

@usuario_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        usuario = Usuario.query.filter_by(email=form.email.data).first()
        if usuario is None or not usuario.check_senha(form.senha.data):
            flash('E-mail ou senha inválidos.', 'danger')
            return redirect(url_for('usuarios.login'))
        login_user(usuario)
        return  _redirect_next()
    return render_template('usuario/login.html', form=form)

@usuario_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Você saiu da sua conta.', 'info')
    return redirect(url_for('index'))

@usuario_bp.route('/excluir/<int:id>/', methods=['POST'])
@login_required
def delete_usuario(id):
    usuario = Usuario.get_by_id(id)
    if usuario.id != current_user.id:
        abort(403)
    try:
        usuario.delete()
        flash('Usuário excluído com sucesso!', 'success')
    except Exception as e:
        flash(f'Erro ao excluir usuário: {str(e)}', 'danger')
    return redirect(url_for('usuarios.index'))

def _redirect_next():
    next_page = request.args.get('next')
    if not next_page or not next_page.startswith('/') or urlsplit(next_page).netloc:
        next_page = url_for('index')
    return redirect(next_page)
