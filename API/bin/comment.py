"""
Comment resource for user feedback on family names.
Users can post comments on family name results.
"""
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required
from utils.decorators import get_current_user, admin_required
from comment_schemas import CommentSchema, CommentCreateSchema
import json_service


blp = Blueprint("Comments", __name__, description="User comments on family names")


@blp.route("/comments")
class CommentList(MethodView):
    @blp.response(200, CommentSchema(many=True))
    def get(self):
        """Get all comments (public access)"""
        comments = json_service.get_all_comments()
        return comments
    
    @blp.arguments(CommentCreateSchema)
    @blp.response(201, CommentSchema)
    @blp.doc(security=[{"bearerAuth": []}])
    @jwt_required()
    def post(self, comment_data):
        """
        Post a comment on a family name result (authenticated users).
        Users must be logged in to comment.
        """
        current_user = get_current_user()
        
        # Verify family name exists
        family_name_id = comment_data['family_name_id']
        family_name_obj = json_service.get_family_name_by_id(family_name_id)
        
        if not family_name_obj:
            abort(404, message=f"Family name with ID {family_name_id} not found.")
        
        # Create comment
        comment = json_service.add_comment(
            family_name_id=family_name_id,
            family_name=comment_data['family_name'],
            user_id=current_user.id,
            username=current_user.username,
            comment_text=comment_data['comment_text']
        )
        
        return comment


@blp.route("/comments/<int:comment_id>")
class Comment(MethodView):
    @blp.response(200, CommentSchema)
    def get(self, comment_id):
        """Get a specific comment"""
        comment = json_service.get_comment_by_id(comment_id)
        if not comment:
            abort(404, message="Comment not found.")
        return comment
    
    @blp.doc(security=[{"bearerAuth": []}])
    @jwt_required()
    @admin_required
    def delete(self, comment_id):
        """Delete a comment (admin only)"""
        success = json_service.delete_comment(comment_id)
        if not success:
            abort(404, message="Comment not found.")
        return {"message": "Comment deleted successfully."}, 200


@blp.route("/family-names/<int:family_name_id>/comments")
class FamilyNameComments(MethodView):
    @blp.response(200, CommentSchema(many=True))
    def get(self, family_name_id):
        """Get all comments for a specific family name"""
        # Verify family name exists
        family_name = json_service.get_family_name_by_id(family_name_id)
        if not family_name:
            abort(404, message="Family name not found.")
        
        comments = json_service.get_comments_for_family_name(family_name_id)
        return comments
