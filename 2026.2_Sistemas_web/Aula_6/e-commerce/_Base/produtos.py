from flask import Blueprint

# Criamos o blueprint de produtos
produtos_bp = Blueprint('produtos', __name__)

@produtos_bp.route('/')
def listagem_geral():
    return "Lista de todos os produtos da loja."

@produtos_bp.route('/<int:id>')
def detalhe_produto(id):
    return f"Página do produto #{id}"
