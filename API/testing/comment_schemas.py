"""
Comment schema for user feedback.
"""
from marshmallow import Schema, fields, validate


class CommentCreateSchema(Schema):
    """Schema for creating a new comment"""
    family_name_id = fields.Int(required=True)
    family_name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    comment_text = fields.Str(required=True, validate=validate.Length(min=1, max=1000))


class CommentSchema(Schema):
    """Full comment schema for viewing"""
    id = fields.Int(dump_only=True)
    family_name_id = fields.Int(required=True)
    family_name = fields.Str(required=True)
    user_id = fields.Int(dump_only=True)
    username = fields.Str(dump_only=True)
    comment_text = fields.Str(required=True)
    created_at = fields.Str(dump_only=True)
