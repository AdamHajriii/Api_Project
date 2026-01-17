from app import create_app
from db import db, UserModel
from passlib.hash import pbkdf2_sha256
import sys

def create_admin(username, password):
    app = create_app()
    with app.app_context():
        # Check if user exists
        user = UserModel.query.filter_by(username=username).first()
        
        if user:
            print(f"User '{username}' found. Promoting to ADMIN...")
            user.role = "ADMIN"
            user.cards_unlocked = True # Admins should have access
            if password:
                user.password = pbkdf2_sha256.hash(password)
                print("Password updated.")
        else:
            print(f"Creating new ADMIN user '{username}'...")
            user = UserModel(
                username=username,
                password=pbkdf2_sha256.hash(password),
                role="ADMIN",
                cards_unlocked=True
            )
            db.session.add(user)
            
        try:
            db.session.commit()
            print(f"Successfully configured '{username}' as ADMIN.")
        except Exception as e:
            print(f"Error: {e}")
            db.session.rollback()

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python create_admin.py <username> <password>")
    else:
        create_admin(sys.argv[1], sys.argv[2])
