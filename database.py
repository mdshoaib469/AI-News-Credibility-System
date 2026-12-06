
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()


class NewsAnalysis(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    article_title = db.Column(db.String(300), nullable=True)
    article_url = db.Column(db.Text, nullable=True)
    article_content = db.Column(db.Text, nullable=False)
    credibility_status = db.Column(db.String(100), nullable=True)
    credibility_score = db.Column(db.Float, nullable=True)
    explanation = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<NewsAnalysis {self.id}>"
