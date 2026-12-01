# tests/test_opinions.py
import pytest
from opinions_app import create_app
from opinions_app.models import db, Opinion

@pytest.fixture
def app():
    app = create_app()
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    app.config['TESTING'] = True

    with app.app_context():
        db.create_all()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

def test_index_page_with_no_opinions(client):
    response = client.get('/')
    assert response.status_code == 200
    # Используем get_data(as_text=True) для корректной работы с кириллицей
    assert 'Пока нет ни одного мнения' in response.get_data(as_text=True)

def test_add_opinion_form(client):
    response = client.get('/add')
    assert response.status_code == 200

def test_create_opinion(client):
    data = {
        'title': 'Тестовый фильм',
        'text': 'Краткое мнение для теста',
        'source': 'https://example.com'
    }
    response = client.post('/add', data=data, follow_redirects=True)
    assert response.status_code == 200
    assert 'Тестовый фильм' in response.get_data(as_text=True)