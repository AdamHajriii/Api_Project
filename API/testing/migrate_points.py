import sqlite3
import os

db_path = os.path.join('instance', 'data.db')

def migrate():
    print(f"Connecting to {db_path}...")
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        print("Adding 'points' column to 'users' table...")
        cursor.execute("ALTER TABLE users ADD COLUMN points INTEGER NOT NULL DEFAULT 0;")
        conn.commit()
        print("Migration successful!")
    except sqlite3.OperationalError as e:
        if "duplicate column name: points" in str(e):
            print("Column 'points' already exists.")
        else:
            print(f"Migration failed: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    migrate()
