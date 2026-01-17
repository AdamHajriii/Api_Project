"""
Authentication resource.
Handles user registration and login with JWT tokens.
"""
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
from passlib.hash import pbkdf2_sha256
import json
from db import db, UserModel
from schemas import UserAuthSchema, VerifyCardsSchema, VerifyGroceriesSchema


blp = Blueprint("Auth", __name__, description="Authentication operations")


@blp.route("/auth/register")
class Register(MethodView):
    @blp.arguments(UserAuthSchema)
    def post(self, data):
        """
        Register a new user account.
        Default role is USER. Admin accounts must be created manually.
        """
        # Check if username exists
        if UserModel.query.filter_by(username=data["username"]).first():
            abort(409, message="This username is already taken. Please choose a different one or login to your account.")
        
        # Create user with hashed password
        user = UserModel(
            username=data["username"],
            password=pbkdf2_sha256.hash(data["password"]),
            role="USER",
            card_sequence=json.dumps(data.get("card_sequence", []))
        )
        
        db.session.add(user)
        db.session.commit()
        
        return {
            "id": user.id,
            "username": user.username,
            "role": user.role,
            "created_at": user.created_at.isoformat()
        }, 201


@blp.route("/auth/login")
class Login(MethodView):
    @blp.arguments(UserAuthSchema)
    def post(self, data):
        """
        Login and receive JWT access token.
        """
        # Find user
        user = UserModel.query.filter_by(username=data["username"]).first()
        
        # Verify password
        if not user or not pbkdf2_sha256.verify(data["password"], user.password):
            abort(401, message="Authentication failed. The username or password you entered is incorrect.")
        
        # Create JWT token with user ID and role
        access_token = create_access_token(
            identity=str(user.id),
            additional_claims={"role": user.role}
        )
        
        # Reset card/grocery unlock status for new session
        user.cards_unlocked = False
        user.groceries_unlocked = False
        db.session.commit()
        
        return {
            "access_token": access_token,
            "user_id": user.id,
            "username": user.username,
            "role": user.role,
            "cards_unlocked": False,
            "groceries_unlocked": False
        }, 200


@blp.route("/admin/verify-groceries")
class VerifyGroceries(MethodView):
    @jwt_required()
    @blp.arguments(VerifyGroceriesSchema)
    def post(self, data):
        user_id = get_jwt_identity()
        claims = get_jwt()
        
        if claims.get("role") != "ADMIN":
            abort(403, message="Admin access required.")
            
        SECRET_SEQUENCE = ["olive oil", "couscous", "harissa", "tomatoes", "olives"]
        submitted_sequence = data["sequence"]
        
        success = (SECRET_SEQUENCE == submitted_sequence)
        
        # Log the attempt
        from db import AdminVerifyLog
        log = AdminVerifyLog(
            user_id=user_id,
            success=success,
            attempted_sequence=json.dumps(submitted_sequence)
        )
        db.session.add(log)
        db.session.commit()
        
        if success:
            # Grant access
            user = UserModel.query.get(user_id)
            user.groceries_unlocked = True
            db.session.commit()
            return {"unlocked": True, "message": "Dashboard unlocked!"}, 200
        
        return {"unlocked": False, "message": "Incorrect order."}, 400


@blp.route("/auth/verify-cards")
class VerifyCards(MethodView):
    @jwt_required()
    @blp.arguments(VerifyCardsSchema)
    def post(self, data):
        """
        Verify the card sequence and unlock features.
        """
        user_id = get_jwt_identity()
        user = db.get_or_404(UserModel, user_id)
        
        stored_sequence = json.loads(user.card_sequence or "[]")
        submitted_sequence = data["sequence"]
        
        if stored_sequence == submitted_sequence:
            user.cards_unlocked = True
            db.session.commit()
            return {"unlocked": True, "message": "Sequence correct! Features unlocked."}, 200
        
        return {"unlocked": False, "message": "Incorrect sequence."}, 400
