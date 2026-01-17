# Enty Mnin Presentation Outline (15 Slides)

## Slide 1: Title Slide
- **Title**: Enty Mnin (انت منين؟)
- **Subtitle**: A Hybrid 3D Genealogy Platform for Tunisian Heritage
- **Author**: Adam Hajri
- **Tech Keywords**: Flask, React, Three.js, Hybrid Architecture, JWT
- **Visual**: A background image of the 3D classroom/archive environment with the logo overlaid.

## Slide 2: Introduction & Vision
- **Content**: 
    - "Enty Mnin" (Where are you from?) is more than a database; it's a bridge between history and modern tech.
    - Vision: To digitize and gamify the exploration of Tunisian family names.
    - Mission: Create a secure, interactive ecosystem for heritage preservation.
- **Notes**: Start by explaining the cultural significance of the name "Enty Mnin"—it's the first question Tunisians ask each other. Emphasize that we are using high-tech tools to solve an ancient problem: lost history.

## Slide 3: Problem Statement
- **Content**:
    - **Fragmented Data**: Tunisian family histories are often tucked away in physical archives or unorganized digital snippets.
    - **Engagement Gap**: Traditional genealogy tools are dry and non-interactive.
    - **Verification Risk**: Public contributions can lead to data contamination without strict moderation.
- **Notes**: Highlight that current solutions are either too simple (static sites) or too complex (pro-genealogy software). We need a "middle ground" that is fun yet authoritative.

## Slide 4: Technical Architecture
- **Content**:
    - **Backend**: Flask (Python) with a focus on modular Blueprints.
    - **Hybrid Storage**: 
        - **JSON**: Static, authoritative history of hundreds of names (Read-Only).
        - **SQLAlchemy (SQLite)**: Dynamic data (Users, Comments, Suggestions, Points).
    - **Frontend**: Vite-powered React with React Three Fiber (R3F).
- **Notes**: Explain the rationale for the hybrid approach: JSON for speed and "source of truth," and SQL for the interactive social layer. Mention the use of Smorest for automatic documentation.

## Slide 5: The API Layer (Flask-Smorest)
- **Content**:
    - **Specification**: OpenAPI 3.0.3 compliant.
    - **Documentation**: Real-time Swagger UI at `/swagger`.
    - **Organization**: Blueprint-based architecture (`auth`, `users`, `family_names`, `comments`, `suggestions`).
    - **Standards**: RESTful principles, JSON responses, clear HTTP status codes.
- **Notes**: This is for the API teacher. Show off the Smorest integration—how it validates inputs and documents outputs automatically. It's about "clean code" and "industry standards."

## Slide 6: Data Modeling (SQL Entities)
- **Content**:
    - **UserModel**: RBAC (User/Admin), `points`, and `card_sequence` (MFA).
    - **SuggestionModel**: A state-machine workflow (`PENDING`, `APPROVED`, `REJECTED`).
    - **CommentModel**: Polymorphic-style link to family names from the JSON DB.
    - **Relationships**: 1:N for Users -> Comments/Suggestions.
- **Notes**: Explain the `status` field in suggestions. It's a mini-workflow. Mention how we handle the link between a SQL `Comment` and a JSON record (using the name as a unique key).

## Slide 7: The Hybrid Data Flow
- **Content**:
    - **Mechanism**: The API acts as an aggregator.
    - **Search Flow**: 
        1. Fetch data from `db.json`.
        2. Filter name match.
        3. Query `data.db` for associated comments of that specific name.
        4. Join results into a single unified JSON response.
- **Visual Suggestion**: A flowchart showing a single request splitting into two data sources and merging into one response.
- **Notes**: This is the "secret sauce." Users don't know it's hybrid; they just see a rich data object.

## Slide 8: Security Framework (JWT & RBAC)
- **Content**:
    - **Primary Auth**: JWT (flask-jwt-extended) stored in local storage/headers.
    - **Role-Based Access**: 
        - **User**: Search, post suggestions, comment.
        - **Admin**: Audit logs, user management, suggestion review.
    - **Audit Logs**: Backend tracking of critical admin actions.
- **Notes**: Emphasize that "Admin" isn't just a label—it's a set of permissions enforced at the decorator level in Flask.

## Slide 9: Culturally-Informed MFA (Gamified Security)
- **Content**:
    - **Card Sequence**: A visual 2FA where users select a sequence of cards in the 3D world.
    - **Grocery List (Admin)**: A second-factor verification using a "Tunisian Grocery List" concept.
    - **Innovation**: Security is part of the gameplay, making it less intrusive and more memorable.
- **Notes**: This is a great creative highlight. Instead of a boring OTP, we use a spatial memory task (the cards) or a cultural item (the grocery list).

## Slide 10: The 3D Hub (React Three Fiber)
- **Content**:
    - **Environment**: Custom GLB classroom/archive.
    - **First-Person Navigation**: WASD + Mouse controls for immersion.
    - **Spatial UI**: Floating 3D labels and interactive objects (The Bag, The Desk).
    - **Performance**: Optimized textures and geometry for web-based 3D.
- **Notes**: Explain how we bridge the 2D UI with the 3D world using React states. When you click a 3D book, it triggers a 2D API call.

## Slide 11: Gamification & Points Ecosystem
- **Content**:
    - **Incentive**: +3 Points for Approved Suggestions, -1 for Rejections.
    - **Engagement**: Points displayed in the 3D HUD (Pause Menu) and User Profile.
    - **Quality Control**: The point deduction discourages spamming low-quality suggestions.
- **Notes**: Mention that these points could later be used for "titles" or "unlocking new 3D zones."

## Slide 12: Admin Ecosystem & Moderation
- **Content**:
    - **Live Dashboard**: React-based panel for auditing.
    - **Decision Flow**: One-click Approve/Reject with optional reason text.
    - **Atomicity**: Approving a suggestion updates the UI and awards points in a single transaction.
- **Notes**: Show how the Admin verifies the "Grocery List" before gaining access. It's about layers of trust.

## Slide 13: Challenges & Improvisation
- **Content**:
    - **Time Management**: Balancing 3D aesthetics with robust API logic.
    - **CORS Issues**: Managing communication between Vite (5173) and Flask (5001).
    - **Performance**: Real-time rendering of 100+ names and comments without lag.
- **Notes**: Be honest about the "hacks" or "innovative workarounds" used. Teachers love hearing how you solved real-world bugs.

## Slide 14: Future Work & Scalability
- **Content**:
    - **Cloud Deployment**: Moving from SQLite to PostgreSQL + Redis.
    - **Mobile PWA**: Responsive 3D controls for touch devices.
    - **AI Integration**: Auto-summarizing family history using LLMs based on user submissions.
    - **VR Mode**: WebXR support for full immersion.
- **Notes**: Show you're thinking big. Scale is always a key topic for high-level technical presentations.

## Slide 15: Conclusion & Q&A
- **Content**:
    - Recap: A technically sound, culturally resonant, and visually stunning platform.
    - Final Quote: "Reviving history through the lens of modern tech."
    - Contact & GitHub Link.
- **Notes**: End with a strong visual and be prepared for API-specific questions (e.g., "What happens if the JSON file is huge?").
