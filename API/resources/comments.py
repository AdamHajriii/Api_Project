"""
Comment endpoints.
Users can post and delete their own comments.
Admins can delete any comment.
"""
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from flask import request
from db import db, CommentModel, UserModel
import json_service
from schemas import CommentSchema


blp = Blueprint("Comments", __name__, description="Comment operations")


@blp.route("/family-names/<string:family_name>/comments")
class FamilyNameComments(MethodView):
    @jwt_required()
    @blp.arguments(CommentSchema)
    def post(self, data, family_name):
        """
        Post a comment on a family name.
        Family name must exist in db.json.
        Requires cards to be unlocked.
        """
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        
        # Security: User must have verified cards
        if user.role != 'ADMIN' and not user.cards_unlocked:
            abort(403, message="You must verify your card sequence to unlock this feature.")
            
        # Verify family name exists in JSON
        family_data = json_service.get_family_name_by_name(family_name)
        if not family_data:
            abort(404, message=f"Family name '{family_name}' not found.")
        
        # Create comment
        comment = CommentModel(
            family_name=family_data['name'],  # Use canonical name from JSON
            user_id=user_id,
            text=data['text']
        )
        
        db.session.add(comment)
        db.session.commit()
        
        return {
            "id": comment.id,
            "family_name": comment.family_name,
            "user_id": comment.user_id,
            "text": comment.text,
            "created_at": comment.created_at.isoformat()
        }, 201
    
    @jwt_required(optional=True)
    def get(self, family_name):
        """Get all comments for a family name (public access)"""
        # Verify family name exists
        family_data = json_service.get_family_name_by_name(family_name)
        if not family_data:
            abort(404, message=f"Family name '{family_name}' not found.")
        
        comments = CommentModel.query.filter_by(family_name=family_data['name']).all()
        
        return [{
            "id": c.id,
            "family_name": c.family_name,
            "user_id": c.user_id,
            "username": c.user.username,
            "text": c.text,
            "created_at": c.created_at.isoformat()
        } for c in comments], 200


@blp.route("/comments/<int:comment_id>")
class CommentDelete(MethodView):
    @jwt_required()
    def delete(self, comment_id):
        """Delete a comment. Users can delete own comments, admins can delete any."""
        user_id = int(get_jwt_identity())
        claims = get_jwt()
        user_role = claims.get('role', 'USER')
        
        comment = CommentModel.query.get_or_404(comment_id)
        
        # Authorization: own comment or admin
        if comment.user_id != user_id and user_role != 'ADMIN':
            abort(403, message="You can only delete your own comments.")
        
        # Security: User must have verified cards
        user = UserModel.query.get_or_404(user_id)
        if user.role != 'ADMIN' and not user.cards_unlocked:
            abort(403, message="You must verify your card sequence to unlock this feature.")
            
        db.session.delete(comment)
        db.session.commit()
        
        return {"message": "Comment deleted successfully."}, 200


# Admin endpoints
@blp.route("/admin/comments")
class AdminComments(MethodView):
    @jwt_required()
    def get(self):
        """Get all comments (admin only)"""
        claims = get_jwt()
        if claims.get('role') != 'ADMIN':
            abort(403, message="Admin access required.")
        
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        if not user.groceries_unlocked:
            abort(403, message="You must verify the grocery list to unlock this feature.")
        
        comments = CommentModel.query.all()
        
        return [{
            "id": c.id,
            "family_name": c.family_name,
            "user_id": c.user_id,
            "username": c.user.username,
            "text": c.text,
            "created_at": c.created_at.isoformat()
        } for c in comments], 200
