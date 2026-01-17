"""
Models package - exports all database models for SQLAlchemy.
"""
from models.user import UserModel
from models.comment import CommentModel
from models.suggestion import SuggestionModel

__all__ = ['UserModel', 'CommentModel', 'SuggestionModel']


