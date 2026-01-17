"""
User self-service endpoints.
Users can only access their own data.
"""
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from passlib.hash import pbkdf2_sha256
from db import db, UserModel, CommentModel, SuggestionModel
from flask import request


blp = Blueprint("Users", __name__, description="User self-service operations")


@blp.route("/users/me")
class UserProfile(MethodView):
    @jwt_required()
    def get(self):
        """Get current user profile"""
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        
        return {
            "id": user.id,
            "username": user.username,
            "role": user.role,
            "points": user.points,
            "created_at": user.created_at.isoformat()
        }, 200
    
    @jwt_required()
    def put(self):
        """Update current user profile (username and/or password)"""
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        
        # Security: User must have verified cards
        if user.role != 'ADMIN' and not user.cards_unlocked:
            abort(403, message="You must verify your card sequence to unlock this feature.")
        
        data = request.get_json()
        
        if "username" in data:
            # Check if new username is taken
            existing = UserModel.query.filter_by(username=data["username"]).first()
            if existing and existing.id != user.id:
                abort(409, message="Username already taken.")
            user.username = data["username"]
        
        if "password" in data:
            user.password = pbkdf2_sha256.hash(data["password"])
        
        db.session.commit()
        
        return {
            "id": user.id,
            "username": user.username,
            "role": user.role
        }, 200

    @jwt_required()
    def delete(self):
        """Delete own user account"""
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        
        # Security: User must have verified cards
        if user.role != 'ADMIN' and not user.cards_unlocked:
            abort(403, message="You must verify your card sequence to unlock this feature.")
            
        db.session.delete(user)
        db.session.commit()
        
        return {"message": "User account deleted successfully."}, 200


@blp.route("/users/me/comments")
class UserComments(MethodView):
    @jwt_required()
    def get(self):
        """Get all comments made by current user"""
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        
        # Security: User must have verified cards
        if user.role != 'ADMIN' and not user.cards_unlocked:
            abort(403, message="You must verify your card sequence to unlock this feature.")
            
        comments = CommentModel.query.filter_by(user_id=user_id).all()
        
        return [{
            "id": c.id,
            "family_name": c.family_name,
            "text": c.text,
            "created_at": c.created_at.isoformat()
        } for c in comments], 200


@blp.route("/users/me/suggestions")
class UserSuggestions(MethodView):
    @jwt_required()
    def get(self):
        """Get all suggestions submitted by current user"""
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        
        # Security: User must have verified cards
        if user.role != 'ADMIN' and not user.cards_unlocked:
            abort(403, message="You must verify your card sequence to unlock this feature.")
            
        suggestions = SuggestionModel.query.filter_by(user_id=user_id).all()
        
        return [{
            "id": s.id,
            "suggested_name": s.suggested_name,
            "origin": s.origin,
            "region": s.region,
            "history": s.history,
            "status": s.status,
            "created_at": s.created_at.isoformat(),
            "reviewed_at": s.reviewed_at.isoformat() if s.reviewed_at else None,
            "rejection_reason": s.rejection_reason
        } for s in suggestions], 200


@blp.route("/admin/users")
class AdminUsers(MethodView):
    @jwt_required()
    def get(self):
        """Get all users (Admin only)"""
        claims = get_jwt()
        if claims.get('role') != 'ADMIN':
            abort(403, message="Admin access required.")
            
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        if not user.groceries_unlocked:
            abort(403, message="You must verify the grocery list to unlock this feature.")
            
        users = UserModel.query.all()
        
        return [{
            "id": u.id,
            "username": u.username,
            "role": u.role,
            "points": u.points,
            "created_at": u.created_at.isoformat()
        } for u in users], 200
