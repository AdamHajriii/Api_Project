# Enty Mnin - Project Documentation

**Enty Mnin** ("Where are you from?") is a hybrid web application designed to explore and document Tunisian family name history. It combines a static, authoritative JSON dataset of family names with a dynamic, user-driven ecosystem for comments and contributions.

## Project Overview

- **Host**: `http://localhost:5001` (Backend) / `http://localhost:5173` (Frontend)
- **Architecture**: Hybrid (Read-only JSON Database + Writeable SQLAlchemy SQLite Database)
- **Tech Stack**: 
  - **Backend**: Flask, Flask-Smorest, SQLAlchemy, JWT (flask-jwt-extended)
  - **Frontend**: React, Vite, Axios, Three.js (via React Three Fiber)

---

## 🎮 User Interface: The 3D Experience

"Enty Mnin" features an immersive 3D environment that serves as the primary navigation hub for users.

- **Environment**: A custom-built 3D classroom/archive environment (`environmentfinal.glb`).
- **Interactions**:
    - **Movement**: Standard WASD/Arrow key movement with a first-person perspective.
    - **Immersive Unlocking**: To access the API features, users must interact with a 3D **Card System** and select their secret sequence directly in the world.
    - **Key Locations**:
        - **Office Archive**: Access to family name search and records.
        - **My Bag**: Access to personal comments and history.
- **HUD & Tools**:
    - **Persistence**: A pause menu (ESC) provides access to a **Brightness Slider** and real-time **Points Display**.
    - **Interaction Prompts**: Dynamic floating labels guide the user to interactive objects.

---

## 🛠️ Admin Dashboard

The Admin Panel is a dedicated management suite for maintaining the community dataset.

- **Secondary Verification**: Even after login, Admins must complete the **Grocery List Verification** to unlock management tools.
- **Management Suites**:
    - **Manage Users**: View and monitor all registered users and their accumulated points.
    - **Manage Comments**: Audit and delete comments across any family name.
    - **Review Suggestions**: A dedicated queue for approving or rejecting user-submitted names.
- **Real-time Approval Flow**: Approving a suggestion instantly awards points to the contributor and moves the name to the database.

---

## 🏗️ Architecture: The Hybrid Approach

The project utilizes two distinct data sources:
1.  **db.json**: An authoritative, read-only dataset containing hundreds of Tunisian family names, their origins, and historical meanings.
2.  **data.db (SQLAlchemy)**: A dynamic SQLite database that stores:
    - **Users**: Account information and roles (USER/ADMIN).
    - **Comments**: Community discussions linked to specific family names.
    - **Suggestions**: User-submitted family names awaiting admin approval.
    - **Points/Logs**: Gamification data and security audit logs.

---

## 🔐 Security & Access Control Flow

The API implements a unique multi-step security verification process:

1.  **JWT Authentication**: Standard header `Authorization: Bearer <token>` required for most endpoints.
2.  **User Verification (Cards)**: Most features require users to verify a secret "Card Sequence" chosen at registration. Until `cards_unlocked` is true, users are restricted to their profile.
3.  **Admin Verification (Groceries)**: Admin dashboards require a second-factor verification of a secret "Grocery List".

---

## 🏆 Scoring System

To encourage quality contributions, the project uses a point-based system:
- **+3 Points**: Awarded when an admin **approves** your family name suggestion.
- **-1 Point**: Deducted when an admin **rejects** your suggestion.
- **Display**: Points are visible in the user profile and the 3D pause menu.

---

## 🚀 API Reference

### 1. System Endpoints
| Endpoint | Method | Auth | Description |
| :--- | :--- | :--- | :--- |
| `/` | GET | None | API metadata and available endpoints. |
| `/health` | GET | None | Simple health check for the server. |

### 2. Authentication
| Endpoint | Method | Auth | Body Params | Description |
| :--- | :--- | :--- | :--- | :--- |
| `/auth/register` | POST | None | `username`, `password`, `card_sequence` | Creates a new account. |
| `/auth/login` | POST | None | `username`, `password` | Returns a JWT access token. |
| `/auth/verify-cards` | POST | JWT | `sequence` (list) | Unlocks user features if sequence matches. |
| `/admin/verify-groceries` | POST | JWT (Admin) | `sequence` (list) | Unlocks admin features if sequence matches. |

### 3. Family Names (JSON Search)
| Endpoint | Method | Auth | Query Params | Description |
| :--- | :--- | :--- | :--- | :--- |
| `/family-names` | GET | JWT + Cards | `?search=name` | Searches the JSON DB and includes SQLAlchemy comments. |

### 4. Users (Self-Service)
| Endpoint | Method | Auth | Body Params | Description |
| :--- | :--- | :--- | :--- | :--- |
| `/users/me` | GET | JWT | None | Returns self profile data and points. |
| `/users/me` | PUT | JWT + Cards | `username`, `password` | Updates profile details. |
| `/users/me` | DELETE| JWT + Cards | None | Deletes the current user account. |
| `/users/me/comments` | GET | JWT + Cards | None | Returns all comments made by this user. |
| `/users/me/suggestions`| GET| JWT + Cards | None | Returns all suggestions submitted by user. |

### 5. Comments
| Endpoint | Method | Auth | Body Params | Description |
| :--- | :--- | :--- | :--- | :--- |
| `/family-names/{name}/comments` | POST | JWT + Cards | `text` | Adds a comment to a family name. |
| `/family-names/{name}/comments` | GET | None | None | Public listing of comments for a name. |
| `/comments/{id}` | DELETE | JWT + Cards | None | Deletes comment (Owner or Admin). |

### 6. Suggestions
| Endpoint | Method | Auth | Body Params | Description |
| :--- | :--- | :--- | :--- | :--- |
| `/suggestions` | POST | JWT + Cards | `suggested_name`, `origin`, `history` | Submits a name for review. |

### 7. Admin Dashboard
| Endpoint | Method | Auth | Description |
| :--- | :--- | :--- | :--- |
| `/admin/users` | GET | JWT + Groceries | View all registered users and their points. |
| `/admin/comments` | GET | JWT + Groceries | View all comments across the entire site. |
| `/admin/suggestions` | GET | JWT + Groceries | View all pending/reviewed suggestions. |
| `/admin/suggestions/{id}/approve` | PUT | JWT + Groceries | Approve a suggestion (+3 points to user). |
| `/admin/suggestions/{id}/reject` | PUT | JWT + Groceries | Reject with reason (-1 point to user). |
