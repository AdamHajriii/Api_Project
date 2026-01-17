import sqlite3
import os

def migrate():
    db_path = os.path.join('instance', 'data.db')
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Check existing columns
    cursor.execute("PRAGMA table_info(users)")
    columns = [col[1] for col in cursor.fetchall()]

    print(f"Existing columns: {columns}")

    if 'card_sequence' not in columns:
        print("Adding 'card_sequence' column...")
        cursor.execute("ALTER TABLE users ADD COLUMN card_sequence VARCHAR(100)")
    
    if 'cards_unlocked' not in columns:
        print("Adding 'cards_unlocked' column...")
        cursor.execute("ALTER TABLE users ADD COLUMN cards_unlocked BOOLEAN DEFAULT 0 NOT NULL")

    conn.commit()
    conn.close()
    print("Migration completed successfully.")

if __name__ == "__main__":
    migrate()
