from flask import Blueprint

# Criamos o blueprint do carrinho
carrinho_bp = Blueprint('carrinho', __name__)

@carrinho_bp.route('/')
def ver_carrinho():
    return "Itens que você adicionou ao seu carrinho."

@carrinho_bp.route('/adicionar/<int:produto_id>')
def adicionar_item(produto_id):
    return f"Produto {produto_id} adicionado ao carrinho com sucesso!"
