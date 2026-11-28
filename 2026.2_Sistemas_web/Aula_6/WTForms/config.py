# Caminho para o banco de dados SQLite
# evitar circular imports
import os

from flask_sqlalchemy import SQLAlchemy

# Configuração do banco e upload de arquivos
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
class Config:
    SECRET_KEY = os.getenv('SECRET_KEY')
    # Centralizamos a URI do banco aqui (mude para o nome que preferir)
    SQLALCHEMY_DATABASE_URI = 'sqlite:///users.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Define a pasta onde os arquivos serão salvos (ex: pasta 'uploads' dentro de 'static')
    UPLOAD_FOLDER = os.path.join(BASE_DIR, 'static', 'uploads')
    # Limita o tamanho máximo do arquivo para 16 Megabytes
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

db = SQLAlchemy()

