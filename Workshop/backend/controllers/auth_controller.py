import bcrypt
import jwt
import os
from datetime import datetime, timedelta
from models.user_model import UserModel

class AuthController:
    """Authentication controller"""
    
    def __init__(self):
        self.user_model = UserModel()
        self.jwt_secret = os.getenv('JWT_SECRET_KEY')
        self.jwt_expiration_hours = int(os.getenv('JWT_EXPIRATION_HOURS', 24))
    
    def register(self, data):
        """Register a new user"""
        username = data.get('username')
        password = data.get('password')
        
        # Validation
        if not username or not password:
            raise ValueError('Username and password are required')
        
        if len(password) < 6:
            raise ValueError('Password must be at least 6 characters')
        
        # Check if user exists
        existing_user = self.user_model.find_by_username(username)
        if existing_user:
            raise ValueError('Username already exists')
        
        # Hash password
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
        
        # Create user
        user_id = self.user_model.create(username, password_hash)
        
        return {
            'message': 'User registered successfully',
            'user': {
                'id': user_id,
                'username': username
            }
        }
    
    def login(self, data):
        """Authenticate user and return JWT token"""
        username = data.get('username')
        password = data.get('password')
        
        # Validation
        if not username or not password:
            raise ValueError('Username and password are required')
        
        # Find user
        user = self.user_model.find_by_username(username)
        if not user:
            raise ValueError('Invalid credentials')
        
        # Verify password
        if not bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
            raise ValueError('Invalid credentials')
        
        # Generate JWT token
        expiration = datetime.utcnow() + timedelta(hours=self.jwt_expiration_hours)
        token = jwt.encode(
            {
                'user_id': user['id'],
                'username': user['username'],
                'exp': expiration
            },
            self.jwt_secret,
            algorithm='HS256'
        )
        
        return {
            'message': 'Login successful',
            'token': token,
            'user': {
                'id': user['id'],
                'username': user['username']
            }
        }
