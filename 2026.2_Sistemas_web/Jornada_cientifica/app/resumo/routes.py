from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app.extensions import db
from app.resumo.forms import ResumoForm
from app.resumo.models import Modalidades, Resumo

resumo_bp = Blueprint('resumos', __name__, template_folder='templates')

@resumo_bp.route('/', methods=['GET', 'POST'])
@login_required
def index():
    form = ResumoForm()
    if form.validate_on_submit():
        novo_resumo = Resumo(
            titulo=form.titulo.data,
            autor=form.autor.data,
            campus=form.campus.data,
            modalidade=Modalidades(form.modalidade.data),
            resumo=form.resumo.data,
            usuario=current_user)
        novo_resumo.save()
        flash('Resumo cadastrado com sucesso!', 'success')
        return redirect(url_for('index'))

    page = request.args.get('page', 1, type=int)
    pagination = Resumo.get_paginated(page=page, per_page=5)
    resumos = pagination.items
    return render_template('resumo/index.html', form=form, resumos=resumos, pagination=pagination)

@resumo_bp.route('/editar/<int:id>/', methods=['GET', 'POST'])
@login_required
def edit_resumo(id):
    resumo = Resumo.get_by_id(id)
    if resumo.usuario_id != current_user.id:
        abort(403)

    form = ResumoForm(obj=resumo)          # pre-fills titulo, autor, campus, resumo
    form.submit.label.text = 'Salvar alterações'

    if request.method == 'GET':
        # obj= puts the Enum object in the field, but the choices are strings
        form.modalidade.data = resumo.modalidade.value

    if form.validate_on_submit():
        resumo.titulo = form.titulo.data
        resumo.autor = form.autor.data
        resumo.campus = form.campus.data
        resumo.modalidade = Modalidades(form.modalidade.data)
        resumo.resumo = form.resumo.data
        try:
            resumo.update()
            flash('Resumo atualizado com sucesso!', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Erro ao atualizar resumo: {str(e)}', 'danger')
        return redirect(url_for('index'))

    return render_template('resumo/index.html', form=form,
                           titulo_pagina='Editar Resumo',
                           action=url_for('resumos.edit_resumo', id=resumo.id))



@resumo_bp.route('/excluir/<int:id>/', methods=['POST'])
@login_required
def delete_resumo(id):
    resumo = Resumo.get_by_id(id)
    if resumo.usuario_id != current_user.id:
        abort(403)
    try:
        resumo.delete()
        flash('Resumo excluído com sucesso!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Erro ao excluir resumo: {str(e)}', 'danger')
    return redirect(url_for('index'))
