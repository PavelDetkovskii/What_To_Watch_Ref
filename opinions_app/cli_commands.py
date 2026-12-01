# opinions_app/cli_commands.py
from opinions_app import app  # ← важно: импортируем app из __init__.py


@app.cli.command()  # ← это делает функцию CLI-командой
def load_opinions():
    """Загружает мнения из CSV-файла в базу данных."""
    # Здесь будет логика загрузки из opinions.csv
    print('Загрузка мнений...')
    # Пример:
    # with open('opinions.csv', encoding='utf-8') as f:
    #     ...
    print('Мнения загружены!')
