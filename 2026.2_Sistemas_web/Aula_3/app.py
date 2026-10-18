from dataclasses import dataclass

import jinja2
from flask import Flask, abort, render_template, request
from markupsafe import escape

app = Flask(__name__)
app.jinja_env.undefined = jinja2.StrictUndefined

@dataclass
class Item:
    id: int
    nome: str
    categoria: str
    plataforma: str
    status: str

itens = [Item(0, "Headset", "Audio", "PC", "Esgotado"),
        Item(1, "Teclado", "Periférico", "PC", "Disponível"),
        Item(2, "Mouse", "Periférico", "PC", "Disponível"),
        Item(3, "EarBuds", "Audio", "Acessório", "Disponível"),
        Item(4, "Phone-A", "SmartPhone", "Mobile", "Disponível"),
        Item(5, "Phone-B", "SmartPhone", "Mobile", "Esgotado")
        ]

@app.get('/')
def index():

    return render_template("index.html", itens=itens)

@app.route('/product/<int:item_id>')
def product_page(item_id):
    if not any(item.id == item_id for item in itens):
        abort(404)  # "Retorna tela de erro"
    return render_template("product.html", product=itens[item_id])

if __name__ == "__main__":
    print("Running")
    app.run(debug=True, port=5000)


"""
Crie uma aplicação que deve permitir que o usuário veja uma lista completa de itens e, ao clicar em um deles,
seja redirecionado para uma página exclusiva com os detalhes técnicos e o status atual do produto.

Crie um dicionário de objetos no app.py para simular um banco de dados. Cada objeto deve conter: id, nome, categoria,
plataforma e status (ex: 'disponivel', 'esgotado').

Rota Principal (/): Deve renderizar o catálogo completo.
Rota de Detalhes (/game/<int:game_id>): Deve receber o ID pela URL, buscar o jogo correspondente e renderizar uma
página específica. Caso o ID não exista, deve retornar erro 404.

Use estruturas condicionais para exibir mensagens personalizadas e cores diferentes dependendo do status do jogo.

Extra: Adicione uma imagem para cada jogo na pasta static/img/ e exiba-a na página de detalhes.

"""
