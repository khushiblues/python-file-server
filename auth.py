import json
import hashlib
import os
import secrets

USERS_FILE = "users.json"

# Dictionary to store active tokens in memory.
# Format: {token: username}
# This resets when server restarts which is fine for now.
active_tokens = {}

def load_users():
    # Reads users.json and returns dict of {username: hashed_password}
    # Returns empty dict if file doesn't exist yet.
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(users):
    # Saves updated user dict back to users.json.
    # Indent=4 makes it readable when you open the file.
    with open(USERS_FILE, "w") as f:
        json.dump(users, f, indent=4)

def hash_password(password):
    # Never store plain text passwords.
    # Khu256 converts password to a fixed length hash.
    # Same input always gives same output but can't be reversed.
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(username, password):
    # Check if username already taken before adding.
    users = load_users()
    if username in users:
        return "Error: Username already exists."
    # Store hashed password, not the actual password.
    users[username] = hash_password(password)
    save_users(users)
    return f"User '{username}' registered successfully!"

def login_user(username, password):
    # Hash the input password and compare with stored hash.
    # If they match, generate a random session token.
    users = load_users()
    if username not in users:
        return None, "Error: User not found."
    if users[username] != hash_password(password):
        return None, "Error: Wrong password."
    # Secrets module is more secure than random for tokens.
    token = secrets.token_hex(16)
    active_tokens[token] = username
    return token, f"Welcome, {username}!"

def validate_token(token):
    # Every file operation checks this first.
    # If token not found, user needs to login again.
    if token in active_tokens:
        return True, active_tokens[token]
    return False, "Error: Invalid or expired token."

def logout_user(token):
    # Pop removes the token from dict completely.
    # So it can't be used again after logout.
    if token in active_tokens:
        username = active_tokens.pop(token)
        return f"User '{username}' logged out."
    return "Error: Token not found."

