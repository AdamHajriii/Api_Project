import inspect
import os
from app import create_app
from db import UserModel

app = create_app()
with app.app_context():
    print(f"UserModel loaded from: {inspect.getfile(UserModel)}")
    print("UserModel columns:")
    for col in UserModel.__table__.columns:
        print(f"  {col.name}")
