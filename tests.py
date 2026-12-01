# tests.py
import os
import pytest
from flask import Flask
from opinions_app import create_app
from opinions_app.models import db, Opinion


@pytest.fixture
def app():
    app = create_app()
    # БД в памяти для тестов
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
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
    # Проверяем, что показываем сообщение при пустой БД
    assert b'Пока нет ни одного мнения' in response.data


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
    assert b'Тестовый фильм' in response.data


def test_opinion_detail_page(client):
    # Сначала создаём мнение
    with client.application.test_request_context():
        opinion = Opinion(title='Тест', text='Текст мнения',
                          source='', timestamp=None)
        db.session.add(opinion)
        db.session.commit()
        opinion_id = opinion.id

    response = client.get(f'/opinions/{opinion_id}')
    assert response.status_code == 200
    assert b'Тест' in response.data
