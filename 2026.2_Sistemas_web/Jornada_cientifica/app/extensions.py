from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect

csrf = CSRFProtect()

db = SQLAlchemy()

login_manager = LoginManager()
login_manager.login_view = 'usuarios.login'
login_manager.login_message = 'Faça login para submeter um trabalho.'
login_manager.login_message_category = 'warning'
