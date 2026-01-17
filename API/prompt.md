Master Record of Prompts and Technical Implementations for Enty Mnin

This document serves as the definitive record of the development process behind Enty Mnin, capturing all the prompts, design decisions, and technical implementations that shaped the platform. It provides insight into the conceptual and practical steps that allowed us to create a hybrid, gamified, and immersive genealogy system for Tunisian heritage. By combining archival rigor with interactive design, this platform is both a technical achievement and a cultural preservation tool.

🗺️ Project Milestones & Implementation Roadmap
Phase 1: Backend Refactoring & Architecture

Transitioning to a high-performance hybrid data model, optimizing both speed and data integrity.

Prompt: "Refactor backend to use JSON database instead of SQLite/SQLAlchemy"
Implementation: Removed the SQLAlchemy dependency for core archival records; established db.json as the authoritative Level-1 source; implemented utils/json_utils.py for atomic read/write operations to prevent data corruption; created services/json_service.py to handle business logic for merging immutable historical records with dynamic, user-generated comments. This allowed the system to achieve both high read performance and resilience against potential database server failures.

Prompt: "Implement Authentication System"
Implementation: Added /auth/register and /auth/login endpoints; implemented JWT-based authentication using pyjwt; developed custom decorators @token_required and @admin_required to enforce secure, role-based access control. Spatial verification logic via the 3D “Card Sequence” was integrated to add a gamified layer to user authentication.

Prompt: "Create User and Admin API Endpoints"
Implementation: Built resources/users.py to handle user profile retrieval, account updates, and deletion. Admin-only operations were implemented to provide a secure interface for auditing, moderation, and oversight of community contributions.

Prompt: "Restore Family Name API and add Comments/Suggestions"
Implementation: Re-implemented search logic for db.json; integrated comment persistence and a submission queue for community contributions. This hybrid approach allowed merging immutable historical data with dynamic community input while maintaining consistency, ACID compliance, and data safety.

Prompt: "Add endpoints for profile management, account deletion, and JWT-based session validation"
Implementation: Enabled users to manage personal data autonomously while ensuring robust session control.

Prompt: "Protect admin routes with role-based decorators"
Implementation: Added layered protection to ensure only verified administrators could access sensitive management dashboards.

Phase 2: Frontend Development (React)

Creating a responsive, interactive interface with a scalable state management system.

Prompt: "Initialize React Application with Routing"
Implementation: Scaffolded the frontend using Vite; used wouter for lightweight client-side routing; implemented AuthProvider context for global JWT management, enabling dynamic route protection for authenticated vs. unauthenticated users.

Prompt: "Implement Admin Dashboard UI"
Implementation: Created AdminDashboard.jsx with tabs for user oversight, comment moderation, and suggestion review. Dynamic tables, filters, and modals were implemented to efficiently manage community contributions. Admin actions were fully integrated with the backend APIs for seamless moderation.

Prompt: "Integrate Auth Context and session management"
Implementation: AuthProvider context enabled session persistence across page refreshes and cross-component authentication checks.

Phase 3: 3D Classroom Experience (Three.js)

Building an immersive, interactive layer that encourages engagement and gamified verification.

Prompt: "Integrate 3D Environment with Character Controller"
Implementation: Used @react-three/fiber and @react-three/drei to render the environmentfinal.glb model; developed Player.jsx for physics-based WASD navigation; integrated collision detection and camera logic to maintain immersion.

Prompt: "Add Interactive Elements to 3D World"
Implementation: Implemented distance-based 'E' interaction triggers, in-world 3D labels for zones, and OverlayUI.jsx for bridging 3D and 2D interface layers. Users could now interact with objects, complete tasks, and receive immediate feedback.

Prompt: "Unlock 3D environment by clicking cards in a specific order"
Implementation: Implemented gamified spatial verification logic for users (Card Sequence). Completion of the sequence was required to access full platform features, ensuring both engagement and a layer of security.

Prompt: "Admins must complete culturally relevant grocery list to access dashboard"
Implementation: Designed a secondary, culturally-informed MFA using Tunisian grocery items. This design combined local cultural familiarity with robust security, demonstrating the principle of culturally responsive security design.

Prompt: "Add interactive zones for log-out and other actions"
Implementation: Added in-world triggers for user log-out, later integrated into the global Pause Menu for cleaner HUD management.

Prompt: "Adjust object positions, scales, and interactions based on real-time feedback"
Implementation: Iterative refinement of blackboard/office archive positions, scaling characters, and label placements for spatial consistency and usability.

Phase 4: Refinement & Fine-Tuning

Polishing usability, fixing bugs, and finalizing user interactions.

Prompt: "Move backend to port 5001 to avoid conflicts"
Implementation: Changed application port and ensured Pipenv-managed dependencies for consistent deployment across environments.

Prompt: "Fix inverted keybinds and HUD visibility issues"
Implementation: Corrected WASD movement inversion; centered interaction labels; cleaned up redundant exit triggers.

Prompt: "Generate full LaTeX report for project documentation"
Implementation: Compiled project report capturing technical architecture, implementation steps, prompts, and iterative design decisions.

🏷️ Prompt Categories

To better organize the workflow, prompts were grouped into three overarching categories:

Category 1: Resource & Endpoint Modeling

Focus: Establishing core backend logic, APIs, and modularity.

Prompts Used:

Refactor backend to use JSON database instead of SQLite/SQLAlchemy

Implement Authentication System

Create User and Admin API Endpoints

Restore Family Name API and add Comments/Suggestions

Add endpoints for profile management, account deletion, and JWT-based session validation

Protect admin routes with role-based decorators

Implementation Highlights:

Modular Blueprints (Auth, FamilyNames, User, Admin)

JWT authentication and role-based decorators

Separation of archival vs transactional data via hybrid JSON + SQL approach

Full CRUD operations for users, comments, and suggestions

Category 2: Data Modeling

Focus: Handling historical and dynamic data in a hybrid architecture.

Prompts Used:

Keep the JSON for historical records but use SQLite for dynamic content

Accept card_sequence as a list during registration

Merge immutable JSON data with SQL-stored comments and user suggestions

Implement atomic read/write utilities for JSON safety

Design submission queues for community contributions

Implementation Highlights:

db.json as Level-1 read-only cache for archival data

SQLite (data.db) for dynamic, transactional content

ACID compliance and safe concurrency

Hybrid architecture optimized for performance, fault-tolerance, and extensibility

Category 3: Interaction Modeling

Focus: 3D gamification, user experience, and culturally-informed verification.

Prompts Used:

Load environment model and integrate character controller

Unlock 3D environment by clicking cards in a specific order

Admins must complete culturally relevant grocery list to access dashboard

Add interactive zones for log-out and other user actions

Adjust object positions, scales, and interactions based on real-time feedback

Integrate overlay UI elements bridging 2D and 3D layers

Implementation Highlights:

WASD physics-based navigation and camera control

Distance-based interaction triggers and in-world labels

Gamified spatial verification (Card Sequence) for users

Culturally responsive MFA (Grocery List) for administrators

Iterative refinement of object positions, scaling, and interaction zones

Category 4: Debugging & Polish

Focus: Ensuring stability, usability, and presentation quality.

Prompts Used:

Move backend to port 5001 to avoid conflicts

Fix inverted keybinds and HUD visibility issues

Clean up exit triggers and redundant interactions

Generate full LaTeX report for project documentation

Implementation Highlights:

Port and dependency isolation using Pipenv

Streamlined 3D interactions for improved UX

Clean and intuitive HUD/overlay design

Comprehensive documentation linking prompts to implementation decisions

This detailed record reflects the iterative, prompt-driven workflow that guided Enty Mnin from initial conception to a fully functional, immersive platform. Each prompt represents a design decision, and each implementation ties directly to the goal of creating a hybrid, gamified, and culturally meaningful genealogy system that preserves and celebrates Tunisian heritage for generations to come.