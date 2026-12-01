# opinions_app/models.py
from opinions_app import db
from datetime import datetime


class Opinion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)  # название фильма
    text = db.Column(db.Text, unique=True, nullable=False)  # текст мнения
    source = db.Column(db.String(256))  # ссылка на источник
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)  # дата создания
    added_by = db.Column(db.String(64))  # автор (опционально)
    