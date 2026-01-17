"""
Admin verification logs for analytics.
Stores in SQLAlchemy database (data.db).
"""
from db import db
from datetime import datetime

class AdminVerifyLog(db.Model):
    __tablename__ = "admin_verify_logs"
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    success = db.Column(db.Boolean, nullable=False)
    attempted_sequence = db.Column(db.String(500), nullable=False)

    def __repr__(self):
        return f"<AdminVerifyLog user_id={self.user_id} success={self.success}>"
