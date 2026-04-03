# Finance Tracking System Backend

This is a Python-powered finance tracking system backend built with FastAPI and SQLite. 
It provides REST APIs for user authentication, record management, and financial summaries, ensuring efficient tracking of income and expenses.

## Requirements

- Python 3.9+

## Setup Instructions

1. **Clone the repository / Enter the folder**
   Ensure you are in the project root directory.

2. **Create a virtual environment (Optional but Recommended)**
   ```sh
   python -m venv venv
   source venv/Scripts/activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

3. **Install Dependencies**
   ```sh
   pip install -r requirements.txt
   ```

4. **Run the Application**
   ```sh
   uvicorn app.main:app --reload
   ```

5. **View API Documentation**
   Open your browser and navigate to:
   - **Swagger UI**: http://127.0.0.1:8000/docs
   - **ReDoc**: http://127.0.0.1:8000/redoc

## Features and Role Based Access

- **Admin**: Can register, login, view, create, update, and delete financial records. Can also view analytics.
- **Analyst**: Can register, login, view financial records, filter them, and view advanced analytics/summary.
- **Viewer**: Can register, login, view and filter financial records. Cannot see analytics or mutate records.

## Default Roles
By default, registration allows you to pick a role. Testing options:
- `admin`
- `analyst`
- `viewer` 

*(Set the `role` field correctly when registering via `/auth/register` endpoints)*

## Project Structure
- `app/`
  - `main.py`: App entry point and configuration setup.
  - `database.py`: Database connection and SQLAlchemy session definitions.
  - `models.py`: Database models mapping to tables.
  - `schemas.py`: Pydantic models for validation and serialization.
  - `auth.py`: JWT and security lifecycle logic.
  - `routers/`: Directory containing endpoints separated by logical usage (`auth.py`, `records.py`, `summary.py`).

## Assumptions Made
1. SQLite is used as the Persistence Layer for simplicity and ease of testing offline. It can be easily swapped for PostgreSQL via SQLAlchemy config change.
2. The records support basic types 'income' and 'expense'.
3. The auth mechanism relies on JWT tokens. The secret key is hardcoded for simplicity in the assignment but should be loaded from env vars in production.
4. Input validation and serialization are strictly managed by Pydantic.
