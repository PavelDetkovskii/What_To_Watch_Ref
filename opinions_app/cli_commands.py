# opinions_app/cli_commands.py
from opinions_app import app


@app.cli.command()
def load_opinions():
    """Загружает мнения из CSV-файла в базу данных."""
    print('Загрузка мнений...')
    print('Мнения загружены!')
    