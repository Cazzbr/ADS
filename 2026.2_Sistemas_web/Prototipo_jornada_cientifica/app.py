import jinja2
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

load_dotenv()
from config import Config, db
from models.resumo import Modalidades, Resumo

app = Flask(__name__)
app.jinja_env.undefined = jinja2.StrictUndefined
app.config.from_object(Config)
db.init_app(app)
with app.app_context():
    db.create_all()


@app.route('/', methods=['GET'])
def home():
    resumos = Resumo.query.all()
    return render_template('index.html', resumos=resumos)

@app.route("/inscreva-se", methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        titulo =request.form.get('titulo', '').strip()
        autor =request.form.get('autor', '').strip()
        campus =request.form.get('campus', '').strip()
        modalidade =request.form.get('modalidade')
        resumo =request.form.get('resumo', '').strip()
        if not all([titulo, autor, campus, resumo]):
            flash("Preencha todos os campos obrigatórios!", "danger")
            return redirect(url_for('form', titulo="Inscreva-se"))

        try:
            modalidade_enum = Modalidades(modalidade)
        except ValueError:
            flash("Modalidade inválida!", "danger")
            return redirect(url_for('form', titulo="Inscreva-se"))
        try:
            db.session.add(Resumo(titulo=titulo, autor=autor, campus=campus, modalidade=modalidade_enum, resumo=resumo)) #type: ignore
            db.session.commit()
        except IntegrityError:
            db.session.rollback()
            flash("Preencha todos os campos obrigatórios!", "danger")
            return redirect(url_for('form', titulo="Inscreva-se"))
        except SQLAlchemyError as e:
            db.session.rollback()
            app.logger.error(f"Erro ao salvar resumo: {e}")
            flash("Erro ao salvar o resumo. Tente novamente.", "danger")
            return redirect(url_for('form', titulo="Inscreva-se"))

        flash("Cadastro realizado com sucesso!", "success")
        return redirect(url_for('home'))
    return render_template('form.html', titulo="Inscreva-se")

if __name__ == "__main__":
    app.run(debug=True, port=5000)
