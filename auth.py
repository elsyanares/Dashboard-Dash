"""
auth.py — CRU RSPON · Authentication & Flask Session Management
"""
from flask import session


USERS = {
    "admin":  {"password": "admin123",  "role": "admin",  "name": "Administrator"},
    "viewer": {"password": "viewer123", "role": "viewer", "name": "Viewer"},
}


def login_user(username: str, password: str) -> bool:
    """Validate credentials and set Flask session. Returns True if success."""
    user = USERS.get(username)
    if user and user["password"] == password:
        session["logged_in"] = True
        session["username"]  = username
        session["role"]      = user["role"]
        session["name"]      = user.get("name", username)
        return True
    return False


def logout_user():
    """Clear Flask session."""
    session.clear()


def get_session() -> dict:
    """Return current session data safely."""
    return {
        "logged_in": session.get("logged_in", False),
        "username":  session.get("username",  ""),
        "role":      session.get("role",      "viewer"),
        "name":      session.get("name",      ""),
    }


def is_logged_in() -> bool:
    """Check if user is currently logged in."""
    return bool(session.get("logged_in", False))


def is_admin() -> bool:
    """Check if current user has admin role."""
    return session.get("role") == "admin"