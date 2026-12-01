# opinions_app/__init__.py
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from settings import Config
from .cli_commands import register_cli_commands

db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    from .views import bp as main_bp
    app.register_blueprint(main_bp)

    # Регистрируем CLI команды, передавая текущий экземпляр app
    register_cli_commands(app)

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        try:
            return render_template('500.html'), 500
        except Exception:
            return "Internal Server Error", 500

    @app.errorhandler(404)
    def page_not_found(error):
        try:
            return render_template('404.html'), 404
        except Exception:
            return "Not Found", 404

    return app


app = create_app()