import logging
import os
from logging.handlers import RotatingFileHandler

from flask import Flask, request

from .config import Config
from .extensions import csrf, db


def configurar_log(app):
    """Log em arquivo (logs/app.log, com rotação) e no console."""
    os.makedirs(app.config["LOG_DIR"], exist_ok=True)
    formato = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s")

    arquivo = RotatingFileHandler(
        os.path.join(app.config["LOG_DIR"], "app.log"),
        maxBytes=1_000_000,
        backupCount=5,
        encoding="utf-8",
    )
    arquivo.setFormatter(formato)

    console = logging.StreamHandler()
    console.setFormatter(formato)

    app.logger.handlers.clear()
    app.logger.addHandler(arquivo)
    app.logger.addHandler(console)
    app.logger.setLevel(app.config["LOG_LEVEL"])
    app.logger.propagate = False

    @app.before_request
    def log_requisicao():
        app.logger.debug("%s %s (IP %s)", request.method, request.path, request.remote_addr)


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    configurar_log(app)
    db.init_app(app)
    csrf.init_app(app)

    from .main import bp as main_bp
    from .modelos import bp as modelos_bp
    from .prompts import bp as prompts_bp
    from .praticas import bp as praticas_bp
    from .contato import bp as contato_bp
    from .erros import bp as erros_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(modelos_bp, url_prefix="/modelos")
    app.register_blueprint(prompts_bp, url_prefix="/prompts")
    app.register_blueprint(praticas_bp, url_prefix="/boas-praticas")
    app.register_blueprint(contato_bp, url_prefix="/contato")
    app.register_blueprint(erros_bp)

    with app.app_context():
        db.create_all()

    app.logger.info("Aplicação DevIA iniciada")
    return app
