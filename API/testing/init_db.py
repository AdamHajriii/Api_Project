"""
Initialize SQLAlchemy database with admin user.
Run this script once to set up the database.
"""
from app import create_app
from db import db, UserModel
from passlib.hash import pbkdf2_sha256


def initialize_database():
    """Create database tables and initial admin user"""
    app = create_app()
    
    with app.app_context():
        print("=" * 60)
        print("Hybrid JSON + SQLAlchemy API - Database Initialization")
        print("=" * 60)
        
        # Create tables
        print("\nCreating database tables...")
        db.create_all()
        print("[OK] Database tables created (users, comments, suggestions)")
        
        # Create admin user if doesn't exist
        admin = UserModel.query.filter_by(username="admin").first()
        
        if not admin:
            print("\nCreating admin user...")
            admin = UserModel(
                username="admin",
                password=pbkdf2_sha256.hash("admin"),
                role="ADMIN"
            )
            db.session.add(admin)
            db.session.commit()
            print("[OK] Admin user created")
            print("  Username: admin")
            print("  Password: admin")
            print("  [!] IMPORTANT: Change the admin password immediately!")
        else:
            print("\n[OK] Admin user already exists")
        
        print("\n" + "=" * 60)
        print("Database initialization complete!")
        print("=" * 60)
        print("\nData Sources:")
        print("  - Family Names: db.json (read-only)")
        print("  - Users/Comments/Suggestions: instance/data.db (SQLAlchemy)")
        print("\nNext steps:")
        print("1. Start the API: python app.py")
        print("2. Visit Swagger UI: http://localhost:5000/swagger")
        print("3. Login with admin credentials")
        print("=" * 60)


if __name__ == "__main__":
    initialize_database()
