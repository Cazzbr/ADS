from dataclasses import dataclass

import jinja2
from flask import Flask, abort, render_template, request
from markupsafe import escape

app = Flask(__name__)
app.jinja_env.undefined = jinja2.StrictUndefined

@dataclass
class Filme:
    id: int
    titulo: str
    genero: str
    lancamento: bool

filmes = [Filme(0, "A Volta do que não foi", "Ação", False),
        Filme(1, "Poeira em alto mar", "Ficção", False),
        Filme(2, "As tranças do rei careca", "Comédia", True),
        ]

@app.get('/')
def index():
    return render_template("index.html", filmes=filmes)

@app.route('/filme/<int:item_id>')
def filme_page(item_id):
    if not any(item.id == item_id for item in filmes):
        abort(404)  # "Retorna tela de erro"
    return render_template("filme.html", filmes=filmes[item_id])

if __name__ == "__main__":
    print("Running")
    app.run(debug=True, port=5000)
