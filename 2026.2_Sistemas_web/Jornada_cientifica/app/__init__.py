from flask import Flask, render_template

from app.config import Config
from app.extensions import csrf, db, login_manager


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    # Register Blueprints
    from app.resumo.routes import resumo_bp
    from app.usuario.routes import usuario_bp
    # from app.turmas.routes import turmas_bp

    app.register_blueprint(resumo_bp, url_prefix='/resumos')
    app.register_blueprint(usuario_bp, url_prefix='/usuarios')
    # app.register_blueprint(turmas_bp, url_prefix='/turmas')

    # Root route redirect
    @app.route('/')
    def index():
        from flask_login import current_user
        from app.resumo.models import Resumo

        if current_user.is_authenticated:
            meus_resumos = Resumo.get_by_usuario(current_user.id)
            outros_resumos = Resumo.get_outros(current_user.id)
        else:
            meus_resumos = []
            outros_resumos = Resumo.get_all()

        return render_template('index.html',
                               meus_resumos=meus_resumos,
                               outros_resumos=outros_resumos)


    # Global 404 handler
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(403)
    def forbidden(e):
        return render_template('errors/403.html'), 403


    # Create database tables
    with app.app_context():
        db.create_all()

    return app
