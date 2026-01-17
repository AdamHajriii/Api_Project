"""
Custom decorators for role-based access control.
Used with JWT authentication to enforce admin/user permissions.
"""
from functools import wraps
from flask_jwt_extended import get_jwt_identity
from flask_smorest import abort
from db import UserModel


def admin_required(fn):
    """
    Decorator to require admin role for endpoint access.
    Must be used after @jwt_required() decorator.
    
    Usage:
        @jwt_required()
        @admin_required
        def admin_only_endpoint():
            pass
    """
    @wraps(fn)
    def wrapper(*args, **kwargs):
        user_id = get_jwt_identity()
        user = UserModel.query.get(int(user_id))
        
        if not user:
            abort(401, message="User not found.")
        
        if user.role != 'admin':
            abort(403, message="Admin access required.")
        
        return fn(*args, **kwargs)
    
    return wrapper


def get_current_user():
    """
    Helper function to get the current authenticated user.
    Must be called within a JWT-protected endpoint.
    
    Returns:
        UserModel: The current user object
    """
    user_id = get_jwt_identity()
    user = UserModel.query.get(int(user_id))
    
    if not user:
        abort(401, message="User not found.")
    
    return user
