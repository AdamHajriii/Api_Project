"""
Comment model - links to family names via name string.
Family names stored in db.json (read-only).
Comments stored in SQLAlchemy (data.db).
"""
from db import db
from datetime import datetime


class CommentModel(db.Model):
    """User comments on family names"""
    __tablename__ = "comments"
    
    id = db.Column(db.Integer, primary_key=True)
    family_name = db.Column(db.String(100), nullable=False, index=True)  # Links to JSON entry
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    text = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Comment on {self.family_name} by user {self.user_id}>"
