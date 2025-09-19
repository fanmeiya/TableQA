import hashlib
import hmac
import json
import os
import time
from datetime import datetime, timedelta
from typing import Optional, Dict, Any

# Simple in-memory user storage (replace with database in production)
_users_db = {}
_user_counter = 1

# Configuration
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-here-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def hash_password(password: str) -> str:
    """Hash password using PBKDF2 with salt."""
    salt = SECRET_KEY.encode('utf-8')
    hash_bytes = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, 100000)
    return hash_bytes.hex()

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify password against hash."""
    return hash_password(plain_password) == hashed_password

def create_access_token(data: Dict[str, Any], expires_delta: Optional[timedelta] = None) -> str:
    """Create JWT-like token (simplified version)."""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    
    to_encode.update({"exp": expire.timestamp()})
    
    # Simple HMAC-based token (replace with proper JWT in production)
    message = json.dumps(to_encode, sort_keys=True)
    signature = hmac.new(
        SECRET_KEY.encode('utf-8'), 
        message.encode('utf-8'), 
        hashlib.sha256
    ).hexdigest()
    
    return f"{message}.{signature}"

def verify_token(token: str) -> Optional[Dict[str, Any]]:
    """Verify and decode token."""
    try:
        message, signature = token.rsplit('.', 1)
        
        # Verify signature
        expected_signature = hmac.new(
            SECRET_KEY.encode('utf-8'),
            message.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
        if not hmac.compare_digest(signature, expected_signature):
            return None
        
        # Decode payload
        payload = json.loads(message)
        
        # Check expiration
        if payload.get("exp", 0) < time.time():
            return None
            
        return payload
    except Exception:
        return None

def create_user(username: str, email: str, password: str) -> Optional[Dict[str, Any]]:
    """Create new user."""
    global _user_counter
    
    # Check if user already exists
    for user in _users_db.values():
        if user["username"] == username or user["email"] == email:
            return None
    
    user_id = _user_counter
    _user_counter += 1
    
    user = {
        "id": user_id,
        "username": username,
        "email": email,
        "password_hash": hash_password(password),
        "created_at": datetime.utcnow().isoformat()
    }
    
    _users_db[user_id] = user
    return {
        "id": user["id"],
        "username": user["username"],
        "email": user["email"]
    }

def authenticate_user(username: str, password: str) -> Optional[Dict[str, Any]]:
    """Authenticate user by username and password."""
    for user in _users_db.values():
        if user["username"] == username:
            if verify_password(password, user["password_hash"]):
                return {
                    "id": user["id"],
                    "username": user["username"],
                    "email": user["email"]
                }
    return None

def get_user_by_id(user_id: int) -> Optional[Dict[str, Any]]:
    """Get user by ID."""
    user = _users_db.get(user_id)
    if user:
        return {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"]
        }
    return None

def get_current_user_id(authorization: str) -> int:
    """Extract user ID from Authorization header and verify token."""
    if not authorization.startswith("Bearer "):
        raise ValueError("Invalid authorization header format")
    
    token = authorization[7:]  # Remove "Bearer " prefix
    payload = verify_token(token)
    
    if not payload:
        raise ValueError("Invalid or expired token")
    
    return payload.get("user_id")

def update_user_profile(user_id: int, email: Optional[str] = None, password: Optional[str] = None) -> bool:
    """Update user profile information."""
    if user_id not in _users_db:
        return False
    
    user = _users_db[user_id]
    
    if email is not None:
        # Check if email is already taken by another user
        for other_id, other_user in _users_db.items():
            if other_id != user_id and other_user["email"] == email:
                raise ValueError("Email already in use")
        user["email"] = email
    
    if password is not None:
        user["password_hash"] = hash_password(password)
    
    return True

# Development helper: add a test user
def init_test_user():
    """Initialize with a test user for development."""
    if not _users_db:
        create_user("admin", "admin@example.com", "admin123")
        print("Created test user: admin / admin123")

if __name__ == "__main__":
    # Test the auth functions
    init_test_user()
    
    # Test authentication
    user = authenticate_user("admin", "admin123")
    print(f"Auth result: {user}")
    
    # Test token
    if user:
        token = create_access_token({"user_id": user["id"], "username": user["username"]})
        print(f"Token: {token}")
        
        decoded = verify_token(token)
        print(f"Decoded: {decoded}")