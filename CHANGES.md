# CHANGES.md

## 🔍 Issues Identified in Legacy Code

1. All logic was written in a single `app.py` file — hard to maintain.
2. SQL queries were written using string formatting — vulnerable to SQL injection.
3. Passwords were stored and compared as plain text — a major security flaw.
4. No input validation or proper error handling.
5. Responses were returned as strings instead of JSON.
6. HTTP status codes were not used correctly.
7. No separation of concerns — mixing routes, DB logic, and server config.

---

## ✅ What I Changed

1. Created a modular project structure using separate files:
   - `routes.py` for Flask routes
   - `models.py` for database logic
   - `utils.py` for helper functions (like password hashing)
   - `db.py` for database connection
2. Secured all SQL queries using parameterized queries (`?` placeholders).
3. Hashed passwords using `werkzeug.security.generate_password_hash`.
4. Implemented password checking with `check_password_hash`.
5. Added input validation for all endpoints.
6. Returned all responses as JSON using `jsonify()`.
7. Used proper HTTP status codes (200, 201, 400, 401, 404, 500).
8. Prevented duplicate user insertion in `init_db.py`.

---

## 📁 Folder Structure (New)

messy-migration/
├── app/
│ ├── init.py # App factory
│ ├── routes.py # All routes
│ ├── models.py # DB logic
│ ├── db.py # DB connection
│ └── utils.py # Password hashing
├── app.py # Starts the Flask app
├── init_db.py # Initializes the database
├── requirements.txt # Required packages
├── CHANGES.md # Summary of refactor

---

## 🤔 Assumptions & Trade-Offs

- Stayed with SQLite for simplicity and no setup overhead.
- Didn’t switch to an ORM (like SQLAlchemy) due to time constraints.
- Didn’t add advanced validation libraries to keep dependencies minimal.
- Didn't implement role-based access, sessions, or JWT tokens.

---

## 🚀 If I Had More Time

- Add proper unit and integration tests with `pytest`.
- Use Marshmallow or Pydantic for schema validation.
- Add logging and error monitoring.
- Integrate with PostgreSQL and use SQLAlchemy ORM.
- Improve user experience with frontend or Swagger API docs.

---

## 🤖 AI Usage

- Used **ChatGPT** for guidance on structure and best practices.
- Reviewed and modified all AI-generated code manually.
- Did not copy-paste code blindly; used AI as a thinking partner.
