import sqlite3
import os

# Path to the database
db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'instance', 'data.db')

def migrate():
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    try:
        print("Attempting to add 'groceries_unlocked' column to 'users' table...")
        cursor.execute("ALTER TABLE users ADD COLUMN groceries_unlocked BOOLEAN DEFAULT 0 NOT NULL")
        print("Success: 'groceries_unlocked' column added.")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("Notice: 'groceries_unlocked' column already exists.")
        else:
            print(f"Error: {e}")
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    migrate()
