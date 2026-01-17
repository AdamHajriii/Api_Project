"""
Schemas for API validation and serialization.
"""
from marshmallow import Schema, fields

class UserAuthSchema(Schema):
    username = fields.String(required=True)
    password = fields.String(required=True)
    card_sequence = fields.List(fields.String(), load_only=True) # List of card IDs

class VerifyCardsSchema(Schema):
    sequence = fields.List(fields.String(), required=True)

class UserProfileSchema(Schema):
    id = fields.Integer(dump_only=True)
    username = fields.String()
    role = fields.String(dump_only=True)
    cards_unlocked = fields.Boolean(dump_only=True)
    created_at = fields.String(dump_only=True)
    password = fields.String(load_only=True)

class CommentSchema(Schema):
    id = fields.Integer(dump_only=True)
    family_name = fields.String(dump_only=True)
    user_id = fields.Integer(dump_only=True)
    username = fields.String(dump_only=True)
    text = fields.String(required=True)
    created_at = fields.String(dump_only=True)

class SuggestionSchema(Schema):
    id = fields.Integer(dump_only=True)
    user_id = fields.Integer(dump_only=True)
    username = fields.String(dump_only=True)
    suggested_name = fields.String(required=True)
    origin = fields.String()
    region = fields.String()
    history = fields.String()
    status = fields.String(dump_only=True)
    created_at = fields.String(dump_only=True)
    reviewed_at = fields.String(dump_only=True)
    reviewed_by = fields.Integer(dump_only=True)
    rejection_reason = fields.String()

class RejectSuggestionSchema(Schema):
    rejection_reason = fields.String(required=True)

class VerifyGroceriesSchema(Schema):
    sequence = fields.List(fields.String(), required=True)
