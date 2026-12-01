from datetime import datetime
from database import db


class Opinion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    # Убрали unique=True, так как мнения часто повторяются
    text = db.Column(db.Text, nullable=False)
    source = db.Column(db.String(256))
    timestamp = db.Column(
        db.DateTime, index=True, default=datetime.utcnow
    )
