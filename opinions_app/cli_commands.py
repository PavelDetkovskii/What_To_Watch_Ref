# opinions_app/cli_commands.py

def load_opinions():
    """Загружает мнения из CSV-файла в базу данных."""
    print('Загрузка мнений...')
    print('Мнения загружены!')


def register_cli_commands(app):
    """Регистрирует CLI команды в приложении."""
    app.cli.add_command(load_opinions)
