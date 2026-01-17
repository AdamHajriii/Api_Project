"""
Suggestion model for user-submitted family name suggestions.
Stored in SQLAlchemy (data.db).
Admin approval can create records, but JSON remains read-only.
"""
from db import db
from datetime import datetime


class SuggestionModel(db.Model):
    """Family name suggestions submitted by users"""
    __tablename__ = "suggestions"
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    
    # Suggested family name data
    suggested_name = db.Column(db.String(100), nullable=False)
    origin = db.Column(db.String(100), nullable=True)
    region = db.Column(db.String(100), nullable=True)
    history = db.Column(db.Text, nullable=True)
    
    # Workflow fields
    status = db.Column(db.String(20), nullable=False, default='PENDING', index=True)  # PENDING, APPROVED, REJECTED
    reviewed_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    reviewed_at = db.Column(db.DateTime, nullable=True)
    rejection_reason = db.Column(db.Text, nullable=True)
    
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    
    # Relationship to reviewer
    reviewer = db.relationship('UserModel', foreign_keys=[reviewed_by], backref='reviewed_suggestions')
    
    def __repr__(self):
        return f"<Suggestion '{self.suggested_name}' - {self.status}>"
