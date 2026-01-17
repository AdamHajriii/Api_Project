"""
Suggestion resource.
Handles user-submitted family name suggestions and admin review workflow.
"""
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required
from db import db, SuggestionModel, FamilyNameModel
from schemas import SuggestionSchema, SuggestionCreateSchema, SuggestionReviewSchema
from utils.decorators import admin_required, get_current_user
from service import get_family_name_history


blp = Blueprint("Suggestions", __name__, description="Family name suggestion workflow")


@blp.route("/suggestions/<int:suggestion_id>")
class Suggestion(MethodView):
    @blp.response(200, SuggestionSchema)
    @blp.doc(security=[{"bearerAuth": []}])
    @jwt_required()
    def get(self, suggestion_id):
        """
        Get specific suggestion by ID.
        Admin can view any suggestion, users can only view their own.
        """
        current_user = get_current_user()
        suggestion = SuggestionModel.query.get_or_404(suggestion_id)
        
        # Check permissions: admin can see all, users only their own
        if current_user.role != 'admin' and suggestion.submitted_by != current_user.id:
            abort(403, message="You can only view your own suggestions.")
        
        return suggestion
    
    @blp.doc(security=[{"bearerAuth": []}])
    @jwt_required()
    @admin_required
    def delete(self, suggestion_id):
        """Delete suggestion (admin only)"""
        suggestion = SuggestionModel.query.get_or_404(suggestion_id)
        db.session.delete(suggestion)
        db.session.commit()
        return {"message": "Suggestion deleted successfully."}, 200


@blp.route("/suggestions")
class SuggestionList(MethodView):
    @blp.response(200, SuggestionSchema(many=True))
    @blp.doc(security=[{"bearerAuth": []}])
    @jwt_required()
    def get(self):
        """
        List suggestions.
        Admin sees all suggestions, users see only their own.
        """
        current_user = get_current_user()
        
        if current_user.role == 'admin':
            # Admin sees all suggestions
            suggestions = SuggestionModel.query.all()
        else:
            # Users see only their own
            suggestions = SuggestionModel.query.filter_by(submitted_by=current_user.id).all()
        
        return suggestions
    
    @blp.arguments(SuggestionCreateSchema)
    @blp.response(201, SuggestionSchema)
    @blp.doc(security=[{"bearerAuth": []}])
    @jwt_required()
    def post(self, suggestion_data):
        """
        Submit a new family name suggestion (authenticated users).
        Status defaults to 'pending' for admin review.
        """
        current_user = get_current_user()
        
        # Create suggestion
        suggestion = SuggestionModel(
            suggested_name=suggestion_data["suggested_name"],
            original_name=suggestion_data.get("original_name"),
            region=suggestion_data.get("region"),
            justification=suggestion_data.get("justification"),
            submitted_by=current_user.id,
            status='pending'
        )
        
        db.session.add(suggestion)
        db.session.commit()
        
        return suggestion


@blp.route("/suggestions/<int:suggestion_id>/approve")
class SuggestionApprove(MethodView):
    @blp.response(200, SuggestionSchema)
    @blp.doc(security=[{"bearerAuth": []}])
    @jwt_required()
    @admin_required
    def put(self, suggestion_id):
        """
        Approve suggestion (admin only).
        
        Validation:
        1. Check if suggested name exists in CSV database (via service)
        2. Validate region matches if provided
        3. If valid, create/update FamilyNameModel entry
        4. Update suggestion status to 'approved'
        """
        current_user = get_current_user()
        suggestion = SuggestionModel.query.get_or_404(suggestion_id)
        
        # Check if already reviewed
        if suggestion.status != 'pending':
            abort(400, message=f"Suggestion already {suggestion.status}.")
        
        # Validate the suggested name using service logic
        historical_data = get_family_name_history(suggestion.suggested_name)
        
        # Check if name exists in CSV database
        # If origin is "Tunisia (not found in database)", it's not validated
        if "not found in database" in historical_data.get("origin", ""):
            abort(400, message="Suggested family name not found in historical database. Cannot approve.")
        
        # Optional: Validate region matches if provided
        if suggestion.region and suggestion.region.lower() not in historical_data.get("origin", "").lower():
            abort(400, message=f"Region mismatch. Database shows origin as: {historical_data['origin']}")
        
        # Check if family name already exists in database
        existing = FamilyNameModel.query.filter_by(name=suggestion.suggested_name).first()
        
        if existing:
            # Update existing entry if needed
            existing.meaning = historical_data.get("meaning")
            existing.history = historical_data.get("history")
            existing.first_recorded = historical_data.get("first_recorded")
        else:
            # Create new family name entry
            family_name = FamilyNameModel(
                name=historical_data["family_name"],
                origin=historical_data["origin"],
                meaning=historical_data["meaning"],
                history=historical_data["history"],
                first_recorded=historical_data["first_recorded"]
            )
            db.session.add(family_name)
        
        # Update suggestion status
        suggestion.status = 'approved'
        suggestion.reviewed_by = current_user.id
        
        db.session.commit()
        
        return suggestion


@blp.route("/suggestions/<int:suggestion_id>/reject")
class SuggestionReject(MethodView):
    @blp.arguments(SuggestionReviewSchema)
    @blp.response(200, SuggestionSchema)
    @blp.doc(security=[{"bearerAuth": []}])
    @jwt_required()
    @admin_required
    def put(self, review_data, suggestion_id):
        """
        Reject suggestion with reason (admin only).
        Requires rejection_reason in request body.
        """
        current_user = get_current_user()
        suggestion = SuggestionModel.query.get_or_404(suggestion_id)
        
        # Check if already reviewed
        if suggestion.status != 'pending':
            abort(400, message=f"Suggestion already {suggestion.status}.")
        
        # Rejection reason is required
        if not review_data.get("rejection_reason"):
            abort(400, message="Rejection reason is required.")
        
        # Update suggestion
        suggestion.status = 'rejected'
        suggestion.reviewed_by = current_user.id
        suggestion.rejection_reason = review_data["rejection_reason"]
        
        db.session.commit()
        
        return suggestion
