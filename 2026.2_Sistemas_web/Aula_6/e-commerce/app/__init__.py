import jinja2
from flask import Flask, redirect, url_for

from .carrinho import cards_bp
from .config import Config
from .extensions import db
from .produtos import products_bp


def create_app(config_object=None):
    app = Flask(__name__)
    app.jinja_env.undefined = jinja2.StrictUndefined


    app.config.from_object(config_object or Config)


    # init extensions
    db.init_app(app)
    with app.app_context():
        db.create_all()

    @app.get('/')
    def index():
        return redirect(url_for('produtos.index'))

    app.register_blueprint(products_bp, url_prefix='/produtos')
    app.register_blueprint(cards_bp, url_prefix='/carrinho')


    return app
