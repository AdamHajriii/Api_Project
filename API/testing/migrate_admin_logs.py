import sqlite3
import os

def migrate():
    db_path = os.path.join('instance', 'data.db')
    if not os.path.exists(db_path):
        print(f"Database not found at {db_path}")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    # Create admin_verify_logs table if it doesn't exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS admin_verify_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            success BOOLEAN NOT NULL,
            attempted_sequence TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    """)

    conn.commit()
    conn.close()
    print("Migration (admin logs) completed successfully.")

if __name__ == "__main__":
    migrate()
