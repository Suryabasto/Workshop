import cx_Oracle
from config.database import db

class UserModel:
    """User model for database operations"""
    
    def create(self, username, password_hash):
        """Create a new user"""
        cursor = db.get_cursor()
        try:
            cursor.execute(
                """
                INSERT INTO USERS (username, password_hash)
                VALUES (:username, :password_hash)
                RETURNING id INTO :user_id
                """,
                username=username,
                password_hash=password_hash,
                user_id=cursor.var(cx_Oracle.NUMBER)
            )
            db.commit()
            user_id = cursor.getvalue(cursor.bindvars['user_id'])
            return int(user_id.getvalue()[0])
        except cx_Oracle.Error as error:
            db.rollback()
            raise
        finally:
            cursor.close()
    
    def find_by_username(self, username):
        """Find user by username"""
        cursor = db.get_cursor()
        try:
            cursor.execute(
                """
                SELECT id, username, password_hash, created_at
                FROM USERS
                WHERE username = :username
                """,
                username=username
            )
            row = cursor.fetchone()
            if row:
                return {
                    'id': row[0],
                    'username': row[1],
                    'password_hash': row[2],
                    'created_at': row[3].isoformat() if row[3] else None
                }
            return None
        finally:
            cursor.close()
    
    def find_by_id(self, user_id):
        """Find user by ID"""
        cursor = db.get_cursor()
        try:
            cursor.execute(
                """
                SELECT id, username, created_at
                FROM USERS
                WHERE id = :user_id
                """,
                user_id=user_id
            )
            row = cursor.fetchone()
            if row:
                return {
                    'id': row[0],
                    'username': row[1],
                    'created_at': row[2].isoformat() if row[2] else None
                }
            return None
        finally:
            cursor.close()
