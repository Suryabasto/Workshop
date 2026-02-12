import cx_Oracle
import os
from dotenv import load_dotenv

load_dotenv()

class Database:
    """Database connection handler for Oracle SQL Developer"""
    
    def __init__(self):
        self.user = os.getenv('ORACLE_USER')
        self.password = os.getenv('ORACLE_PASSWORD')
        self.dsn = os.getenv('ORACLE_DSN')
        self.encoding = os.getenv('ORACLE_ENCODING', 'UTF-8')
        self.connection = None
        
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = cx_Oracle.connect(
                user=self.user,
                password=self.password,
                dsn=self.dsn,
                encoding=self.encoding
            )
            print("Database connection established successfully")
            return self.connection
        except cx_Oracle.Error as error:
            print(f"Database connection error: {error}")
            raise
    
    def disconnect(self):
        """Close database connection"""
        if self.connection:
            self.connection.close()
            print("Database connection closed")
    
    def get_cursor(self):
        """Get database cursor"""
        if not self.connection:
            self.connect()
        return self.connection.cursor()
    
    def commit(self):
        """Commit transaction"""
        if self.connection:
            self.connection.commit()
    
    def rollback(self):
        """Rollback transaction"""
        if self.connection:
            self.connection.rollback()

# Database instance
db = Database()

def init_database():
    """Initialize database tables"""
    connection = db.connect()
    cursor = connection.cursor()
    
    try:
        # Create Users table
        cursor.execute("""
            BEGIN
                EXECUTE IMMEDIATE 'DROP TABLE USERS CASCADE CONSTRAINTS';
            EXCEPTION
                WHEN OTHERS THEN NULL;
            END;
        """)
        
        cursor.execute("""
            CREATE TABLE USERS (
                id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                username VARCHAR2(100) UNIQUE NOT NULL,
                password_hash VARCHAR2(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create Employees table
        cursor.execute("""
            BEGIN
                EXECUTE IMMEDIATE 'DROP TABLE EMPLOYEES CASCADE CONSTRAINTS';
            EXCEPTION
                WHEN OTHERS THEN NULL;
            END;
        """)
        
        cursor.execute("""
            CREATE TABLE EMPLOYEES (
                id NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                name VARCHAR2(200) NOT NULL,
                email VARCHAR2(200) UNIQUE NOT NULL,
                department VARCHAR2(100) NOT NULL,
                role VARCHAR2(100) NOT NULL,
                hire_date DATE NOT NULL,
                salary NUMBER(10, 2) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create trigger for updated_at
        cursor.execute("""
            CREATE OR REPLACE TRIGGER employees_updated_at
            BEFORE UPDATE ON EMPLOYEES
            FOR EACH ROW
            BEGIN
                :NEW.updated_at := CURRENT_TIMESTAMP;
            END;
        """)
        
        connection.commit()
        print("Database tables created successfully")
        
    except cx_Oracle.Error as error:
        print(f"Error creating tables: {error}")
        connection.rollback()
        raise
    finally:
        cursor.close()

if __name__ == "__main__":
    init_database()
