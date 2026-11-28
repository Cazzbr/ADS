from flask import Flask

from carrinho import carrinho_bp

# Importamos os blueprints que criamos nos outros arquivos
from produtos import produtos_bp

app = Flask(__name__)

# Rota da Home Principal do site
@app.route('/')
def index():
    return "<h1>Bem-vindo à nossa Super Loja Virtual!</h1>"
# Registrando os Blueprints com seus respectivos prefixos
app.register_blueprint(produtos_bp, url_prefix='/produtos')
app.register_blueprint(carrinho_bp, url_prefix='/carrinho')

if __name__ == '__main__':
    app.run(debug=True)
