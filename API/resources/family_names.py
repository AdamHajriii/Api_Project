"""
Family name search endpoint.
Reads family names from db.json (read-only).
Includes related comments from SQLAlchemy.
"""
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask import request
from flask_jwt_extended import jwt_required, get_jwt_identity
import json_service
from db import db, CommentModel, UserModel


blp = Blueprint("FamilyNames", __name__, description="Family name search (read-only from JSON)")


@blp.route("/family-names")
class FamilyNameSearch(MethodView):
    @jwt_required()
    def get(self):
        """
        Search for family names from db.json.
        Query parameter: ?search=name
        
        Returns family name with origin, region, history, and related comments.
        Requires cards to be unlocked.
        """
        user_id = int(get_jwt_identity())
        user = UserModel.query.get_or_404(user_id)
        
        # Security: User must have verified cards
        if user.role != 'ADMIN' and not user.cards_unlocked:
            abort(403, message="You must verify your card sequence to unlock this feature.")

        search_query = request.args.get('search', '').strip()
        
        if not search_query:
            abort(400, message="Search query parameter required.")
        
        # Search in JSON database (read-only)
        family_name = json_service.get_family_name_by_name(search_query)
        
        if not family_name:
            abort(404, message=f"Family name '{search_query}' not found.")
        
        # Get related comments from SQLAlchemy
        comments = CommentModel.query.filter_by(family_name=family_name['name']).all()
        
        return {
            "name": family_name['name'],
            "origin": family_name.get('origin'),
            "region": family_name.get('origin'),  # Using origin as region for now
            "meaning": family_name.get('meaning'),
            "history": family_name.get('history'),
            "sources": [family_name.get('first_recorded')] if family_name.get('first_recorded') else [],
            "count": family_name.get('count'),
            "rank": family_name.get('rank'),
            "comments": [{
                "id": c.id,
                "user_id": c.user_id,
                "username": c.user.username,
                "text": c.text,
                "created_at": c.created_at.isoformat()
            } for c in comments]
        }, 200
