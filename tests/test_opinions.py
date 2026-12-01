# tests/test_opinions.py
import os
import pytest
from flask import Flask
from opinions_app import create_app
from opinions_app.models import db, Opinion

@pytest.fixture
def app():
    app = create_app()
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'  # БД в памяти для тестов
    app.config['TESTING'] = True

    with app.app_context():
        db.create_all()
        yield app

    with app.app_context():
        db.drop_all()  # Очищаем БД после тестов

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def db(app):
    with app.app_context():
        yield db

def test_index_page_with_no_opinions(client):
    response = client.get('/')
    assert response.status_code == 200
    assert 'Пока нет ни одного мнения' in response.data  # ← исправлено: убрана b''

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
    assert 'Тестовый фильм' in response.data  # ← тоже убрана b'', если была