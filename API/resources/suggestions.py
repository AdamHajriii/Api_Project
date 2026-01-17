"""
Suggestion endpoints.
Users can submit suggestions, admins can review and approve/reject.
"""
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from flask import request
from db import db, SuggestionModel, UserModel
from datetime import datetime
from schemas import SuggestionSchema, RejectSuggestionSchema


blp = Blueprint("Suggestions", __name__, description="Family name suggestions")


@blp.route("/suggestions")
class SuggestionList(MethodView):
    @jwt_required()
    @blp.arguments(SuggestionSchema)
    def post(self, data):
        """
        Submit a new family name suggestion.
        Status will be set to PENDING.
        Requires cards to be unlocked.
        """
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        
        # Security: User must have verified cards
        if user.role != 'ADMIN' and not user.cards_unlocked:
            abort(403, message="You must verify your card sequence to unlock this feature.")
            
        suggestion = SuggestionModel(
            user_id=user_id,
            suggested_name=data['suggested_name'],
            origin=data.get('origin'),
            region=data.get('region'),
            history=data.get('history'),
            status='PENDING'
        )
        
        db.session.add(suggestion)
        db.session.commit()
        
        return {
            "id": suggestion.id,
            "suggested_name": suggestion.suggested_name,
            "origin": suggestion.origin,
            "region": suggestion.region,
            "history": suggestion.history,
            "status": suggestion.status,
            "created_at": suggestion.created_at.isoformat()
        }, 201


# Admin endpoints
@blp.route("/admin/suggestions")
class AdminSuggestions(MethodView):
    @jwt_required()
    def get(self):
        """Get all suggestions (admin only)"""
        claims = get_jwt()
        if claims.get('role') != 'ADMIN':
            abort(403, message="Admin access required.")
        
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        if not user.groceries_unlocked:
            abort(403, message="You must verify the grocery list to unlock this feature.")
        
        suggestions = SuggestionModel.query.all()
        
        return [{
            "id": s.id,
            "user_id": s.user_id,
            "username": s.user.username,
            "suggested_name": s.suggested_name,
            "origin": s.origin,
            "region": s.region,
            "history": s.history,
            "status": s.status,
            "created_at": s.created_at.isoformat(),
            "reviewed_at": s.reviewed_at.isoformat() if s.reviewed_at else None,
            "reviewed_by": s.reviewed_by,
            "rejection_reason": s.rejection_reason
        } for s in suggestions], 200


@blp.route("/admin/suggestions/<int:suggestion_id>")
class AdminSuggestion(MethodView):
    @jwt_required()
    def get(self, suggestion_id):
        """Get specific suggestion (admin only)"""
        claims = get_jwt()
        if claims.get('role') != 'ADMIN':
            abort(403, message="Admin access required.")
        
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        if not user.groceries_unlocked:
            abort(403, message="You must verify the grocery list to unlock this feature.")
        
        suggestion = SuggestionModel.query.get_or_404(suggestion_id)
        
        return {
            "id": suggestion.id,
            "user_id": suggestion.user_id,
            "username": suggestion.user.username,
            "suggested_name": suggestion.suggested_name,
            "origin": suggestion.origin,
            "region": suggestion.region,
            "history": suggestion.history,
            "status": suggestion.status,
            "created_at": suggestion.created_at.isoformat(),
            "reviewed_at": suggestion.reviewed_at.isoformat() if suggestion.reviewed_at else None,
            "reviewed_by": suggestion.reviewed_by,
            "rejection_reason": suggestion.rejection_reason
        }, 200


@blp.route("/admin/suggestions/<int:suggestion_id>/approve")
class ApproveSuggestion(MethodView):
    @jwt_required()
    def put(self, suggestion_id):
        """
        Approve a suggestion (admin only).
        Updates suggestion status to APPROVED.
        Note: JSON (db.json) remains read-only.
        Admin can manually add to authoritative records if needed.
        """
        claims = get_jwt()
        if claims.get('role') != 'ADMIN':
            abort(403, message="Admin access required.")
        
        admin_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(admin_id)
        if not user.groceries_unlocked:
            abort(403, message="You must verify the grocery list to unlock this feature.")
            
        suggestion = SuggestionModel.query.get_or_404(suggestion_id)
        
        if suggestion.status != 'PENDING':
            abort(400, message=f"Suggestion already {suggestion.status.lower()}.")
        
        suggestion.status = 'APPROVED'
        suggestion.reviewed_by = admin_id
        suggestion.reviewed_at = datetime.utcnow()
        
        # Award points to submitting user
        submitting_user = suggestion.user
        if submitting_user:
            submitting_user.points += 3
        
        db.session.commit()
        
        return {
            "id": suggestion.id,
            "suggested_name": suggestion.suggested_name,
            "status": suggestion.status,
            "reviewed_by": suggestion.reviewed_by,
            "reviewed_at": suggestion.reviewed_at.isoformat()
        }, 200


@blp.route("/admin/suggestions/<int:suggestion_id>/reject")
class RejectSuggestion(MethodView):
    @jwt_required()
    @blp.arguments(RejectSuggestionSchema)
    def put(self, data, suggestion_id):
        """Reject a suggestion with optional reason (admin only)"""
        claims = get_jwt()
        if claims.get('role') != 'ADMIN':
            abort(403, message="Admin access required.")
        
        admin_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(admin_id)
        if not user.groceries_unlocked:
            abort(403, message="You must verify the grocery list to unlock this feature.")
            
        suggestion = SuggestionModel.query.get_or_404(suggestion_id)
        
        if suggestion.status != 'PENDING':
            abort(400, message=f"Suggestion already {suggestion.status.lower()}.")
        
        suggestion.status = 'REJECTED'
        suggestion.reviewed_by = admin_id
        suggestion.reviewed_at = datetime.utcnow()
        suggestion.rejection_reason = data.get('rejection_reason')
        
        # Deduct points from submitting user
        submitting_user = suggestion.user
        if submitting_user:
            submitting_user.points -= 1
        
        db.session.commit()
        
        return {
            "id": suggestion.id,
            "suggested_name": suggestion.suggested_name,
            "status": suggestion.status,
            "reviewed_by": suggestion.reviewed_by,
            "reviewed_at": suggestion.reviewed_at.isoformat(),
            "rejection_reason": suggestion.rejection_reason
        }, 200
