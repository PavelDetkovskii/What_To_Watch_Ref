# opinions_app/__init__.py
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from settings import Config


db = SQLAlchemy()
migrate = Migrate()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Инициализируем расширения
    db.init_app(app)
    migrate.init_app(app, db)

    # Регистрируем Blueprint с роутами
    from .views import bp as main_bp
    app.register_blueprint(main_bp)

    # УБРАЛИ: init_cli(app) — теперь команда регистрируется через декоратор в cli_commands.py

    # Обработчики ошибок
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

# Эта строка ОБЯЗАТЕЛЬНА для тестов
app = create_app()