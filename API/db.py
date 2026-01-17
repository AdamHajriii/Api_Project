"""
Database initialization module.
Configures SQLAlchemy for dynamic data (users, comments, suggestions).
Family names read from db.json (read-only).
"""
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Import models after db initialization
from models.user import UserModel
from models.comment import CommentModel
from models.suggestion import SuggestionModel
from models.admin_log import AdminVerifyLog

__all__ = ['db', 'UserModel', 'CommentModel', 'SuggestionModel', 'AdminVerifyLog']


