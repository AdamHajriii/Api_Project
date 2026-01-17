"""
JSON Database Service.
Handles reading and writing to db.json file.
"""
import json
import os
from threading import Lock
from typing import List, Dict, Optional

# File path for JSON database
DB_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'db.json')

# Thread-safe lock for file operations
_lock = Lock()


def read_db() -> Dict:
    """Read the entire database from JSON file"""
    with _lock:
        try:
            with open(DB_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            # Initialize empty database if file doesn't exist
            return {"family_names": [], "comments": []}
        except json.JSONDecodeError:
            # Return empty database if JSON is invalid
            return {"family_names": [], "comments": []}


def write_db(data: Dict) -> None:
    """Write the entire database to JSON file"""
    with _lock:
        with open(DB_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)


def get_all_family_names() -> List[Dict]:
    """Get all family names from JSON database"""
    db = read_db()
    return db.get('family_names', [])


def get_family_name_by_id(family_name_id: int) -> Optional[Dict]:
    """Get a specific family name by ID"""
    family_names = get_all_family_names()
    for fn in family_names:
        if fn.get('id') == family_name_id:
            return fn
    return None


def get_family_name_by_name(name: str) -> Optional[Dict]:
    """Get a specific family name by name (case-insensitive)"""
    family_names = get_all_family_names()
    name_lower = name.lower().strip()
    for fn in family_names:
        if fn.get('name', '').lower() == name_lower:
            return fn
    return None


def search_family_names(query: str) -> List[Dict]:
    """Search family names by partial name match"""
    family_names = get_all_family_names()
    query_lower = query.lower().strip()
    return [fn for fn in family_names if query_lower in fn.get('name', '').lower()]


def add_comment(family_name_id: int, family_name: str, user_id: int, username: str, comment_text: str) -> Dict:
    """Add a comment to the JSON database"""
    db = read_db()
    comments = db.get('comments', [])
    
    # Generate new comment ID
    new_id = max([c.get('id', 0) for c in comments], default=0) + 1
    
    from datetime import datetime
    now = datetime.utcnow().isoformat() + 'Z'
    
    new_comment = {
        "id": new_id,
        "family_name_id": family_name_id,
        "family_name": family_name,
        "user_id": user_id,
        "username": username,
        "comment_text": comment_text,
        "created_at": now
    }
    
    comments.append(new_comment)
    db['comments'] = comments
    write_db(db)
    
    return new_comment


def get_comments_for_family_name(family_name_id: int) -> List[Dict]:
    """Get all comments for a specific family name"""
    db = read_db()
    comments = db.get('comments', [])
    return [c for c in comments if c.get('family_name_id') == family_name_id]


def get_all_comments() -> List[Dict]:
    """Get all comments"""
    db = read_db()
    return db.get('comments', [])


def get_comment_by_id(comment_id: int) -> Optional[Dict]:
    """Get a specific comment by ID"""
    comments = get_all_comments()
    for c in comments:
        if c.get('id') == comment_id:
            return c
    return None


def delete_comment(comment_id: int) -> bool:
    """Delete a comment from the database"""
    db = read_db()
    comments = db.get('comments', [])
    
    # Filter out the comment to delete
    new_comments = [c for c in comments if c.get('id') != comment_id]
    
    if len(new_comments) == len(comments):
        return False  # Comment not found
    
    db['comments'] = new_comments
    write_db(db)
    return True
