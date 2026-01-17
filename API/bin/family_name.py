"""
Family Name resource (JSON Database Version).
Retrieves family names from db.json file.
Public read access.
"""
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from schemas import PlainFamilyNameSchema
import json_service


blp = Blueprint("FamilyNames", __name__, description="Operations on family names (JSON database)")


@blp.route("/family-names")
class FamilyNameList(MethodView):
    @blp.response(200, PlainFamilyNameSchema(many=True))
    def get(self):
        """
        List all family names from JSON database (public endpoint).
        Data is retrieved from db.json file.
        """
        family_names = json_service.get_all_family_names()
        return family_names


@blp.route("/family-names/<int:family_name_id>")
class FamilyNameById(MethodView):
    @blp.response(200, PlainFamilyNameSchema)
    def get(self, family_name_id):
        """Get family name by ID from JSON database"""
        family_name = json_service.get_family_name_by_id(family_name_id)
        
        if not family_name:
            abort(404, message="Family name not found.")
        
        return family_name


@blp.route("/family-names/search/<string:name>")
class FamilyNameByName(MethodView):
    @blp.response(200, PlainFamilyNameSchema)
    def get(self, name):
        """
        Search for family name by name from JSON database.
        Case-insensitive exact match.
        """
        family_name = json_service.get_family_name_by_name(name)
        
        if not family_name:
            abort(404, message=f"Family name '{name}' not found in database.")
        
        return family_name
