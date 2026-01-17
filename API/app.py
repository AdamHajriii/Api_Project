"""
Family Name API - Hybrid JSON + SQLAlchemy
Reads family names from db.json (read-only).
Stores dynamic data in SQLAlchemy (users, comments, suggestions).
"""
from flask import Flask
from flask_smorest import Api
from flask_jwt_extended import JWTManager
from flask_cors import CORS
import os
from db import db

# Import blueprints
from resources.auth import blp as AuthBlueprint
from resources.users import blp as UsersBlueprint
from resources.family_names import blp as FamilyNamesBlueprint
from resources.comments import blp as CommentsBlueprint
from resources.suggestions import blp as SuggestionsBlueprint


def create_app(db_url=None):
    """Application factory pattern"""
    app = Flask(__name__)
    CORS(app, resources={r"/*": {"origins": "*"}})
    
    # ========================================================================
    # API Configuration
    # ========================================================================
    app.config["API_TITLE"] = "Tunisian Family Name History API"
    app.config["API_VERSION"] = "v3.0"
    app.config["OPENAPI_VERSION"] = "3.0.3"
    app.config["OPENAPI_URL_PREFIX"] = "/"
    app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger"
    app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"
    
    # ========================================================================
    # Database Configuration (SQLAlchemy for dynamic data)
    # ========================================================================
    instance_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'instance')
    if not os.path.exists(instance_path):
        os.makedirs(instance_path)
    
    db_path = os.path.join(instance_path, 'data.db')
    app.config["SQLALCHEMY_DATABASE_URI"] = db_url or os.getenv("DATABASE_URL", f"sqlite:///{db_path}")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["PROPAGATE_EXCEPTIONS"] = True
    
    # ========================================================================
    # JWT Configuration
    # ========================================================================
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "dev-secret-key-change-in-production")
    
    # ========================================================================
    # Initialize Extensions
    # ========================================================================
    db.init_app(app)
    jwt = JWTManager(app)
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    # Initialize API
    api = Api(app)
    
    # ========================================================================
    # Register Blueprints
    # ========================================================================
    api.register_blueprint(AuthBlueprint)
    api.register_blueprint(UsersBlueprint)
    api.register_blueprint(FamilyNamesBlueprint)
    api.register_blueprint(CommentsBlueprint)
    api.register_blueprint(SuggestionsBlueprint)
    
    # ========================================================================
    # Health Check Endpoint
    # ========================================================================
    @app.route('/health')
    def health_check():
        """Simple health check endpoint"""
        return {"status": "healthy", "version": "3.0", "architecture": "hybrid-json-sqlalchemy"}, 200
    
    @app.route('/')
    def index():
        """API information"""
        return {
            "message": "Tunisian Family Name History API",
            "version": "3.0",
            "architecture": "Hybrid (JSON read-only + SQLAlchemy)",
            "documentation": "/swagger",
            "endpoints": {
                "authentication": {
                    "register": "POST /auth/register",
                    "login": "POST /auth/login"
                },
                "users": {
                    "profile": "GET /users/me",
                    "update": "PUT /users/me",
                    "comments": "GET /users/me/comments",
                    "suggestions": "GET /users/me/suggestions"
                },
                "family_names": {
                    "search": "GET /family-names?search=name"
                },
                "comments": {
                    "post": "POST /family-names/{name}/comments",
                    "list": "GET /family-names/{name}/comments",
                    "delete": "DELETE /comments/{id}",
                    "admin_list": "GET /admin/comments"
                },
                "suggestions": {
                    "submit": "POST /suggestions",
                    "admin_list": "GET /admin/suggestions",
                    "admin_view": "GET /admin/suggestions/{id}",
                    "approve": "PUT /admin/suggestions/{id}/approve",
                    "reject": "PUT /admin/suggestions/{id}/reject"
                }
            }
        }, 200
    
    return app


# Create default app instance
app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
