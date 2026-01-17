"""
User model for authentication and authorization.
Stores in SQLAlchemy database (data.db).
"""
from db import db
from datetime import datetime


class UserModel(db.Model):
    """User account with role-based access"""
    __tablename__ = "users"
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    password = db.Column(db.String(256), nullable=False)  # Hashed
    role = db.Column(db.String(20), nullable=False, default='USER')  # USER or ADMIN
    points = db.Column(db.Integer, nullable=False, default=0)
    card_sequence = db.Column(db.String(100), nullable=True) # JSON string of card IDs
    cards_unlocked = db.Column(db.Boolean, nullable=False, default=False)
    groceries_unlocked = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Relationships
    comments = db.relationship('CommentModel', backref='user', lazy=True, cascade='all, delete-orphan')
    suggestions = db.relationship('SuggestionModel', foreign_keys='SuggestionModel.user_id', backref='user', lazy=True, cascade='all, delete-orphan')

    
    def __repr__(self):
        return f"<User {self.username} ({self.role})>"
