# Hybrid JSON + SQLAlchemy API - Implementation

## Architecture

### Data Sources
1. **db.json** - READ-ONLY family names content
2. **data.db (SQLAlchemy)** - Dynamic data (users, comments, suggestions)

### Models (SQLAlchemy)
- User (username, password, role: USER/ADMIN)
- Comment (family_name, user_id, text)
- Suggestion (user_id, suggested_name, origin, region, history, status)

### Endpoints
- `/auth/*` - Authentication
- `/users/me/*` - User self-service
- `/family-names` - Read from JSON, comments from SQLAlchemy
- `/comments/*` - SQLAlchemy CRUD
- `/suggestions/*` - User submission
- `/admin/*` - Admin operations

All dynamic data persists to SQLAlchemy, family name content read from JSON.
