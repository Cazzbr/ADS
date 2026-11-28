from flask import Blueprint

cards_bp = Blueprint('cards', __name__, template_folder='templates')


# IMPORTANTE: Importar as rotas no final do arquivo para o Blueprint registrá-las
from . import routes
