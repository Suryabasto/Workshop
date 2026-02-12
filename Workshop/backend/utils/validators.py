import re
from datetime import datetime

def validate_email(email):
    """Validate email format"""
    if not email:
        return False
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_date(date_string):
    """Validate date format (YYYY-MM-DD)"""
    try:
        datetime.strptime(date_string, '%Y-%m-%d')
        return True
    except (ValueError, TypeError):
        return False

def validate_salary(salary):
    """Validate salary is a positive number"""
    try:
        salary_float = float(salary)
        return salary_float > 0
    except (ValueError, TypeError):
        return False

def validate_employee_data(data):
    """Validate employee data"""
    # Required fields
    required_fields = ['name', 'email', 'department', 'role', 'hire_date', 'salary']
    for field in required_fields:
        if field not in data or not data[field]:
            return False, f'{field} is required'
    
    # Validate name
    name = data.get('name', '').strip()
    if len(name) < 2 or len(name) > 200:
        return False, 'Name must be between 2 and 200 characters'
    
    # Validate email
    email = data.get('email', '').strip()
    if not validate_email(email):
        return False, 'Invalid email format'
    
    # Validate department
    department = data.get('department', '').strip()
    if len(department) < 2 or len(department) > 100:
        return False, 'Department must be between 2 and 100 characters'
    
    # Validate role
    role = data.get('role', '').strip()
    if len(role) < 2 or len(role) > 100:
        return False, 'Role must be between 2 and 100 characters'
    
    # Validate hire_date
    hire_date = data.get('hire_date')
    if not validate_date(hire_date):
        return False, 'Invalid hire date format. Use YYYY-MM-DD'
    
    # Check if hire date is not in the future
    hire_date_obj = datetime.strptime(hire_date, '%Y-%m-%d')
    if hire_date_obj > datetime.now():
        return False, 'Hire date cannot be in the future'
    
    # Validate salary
    salary = data.get('salary')
    if not validate_salary(salary):
        return False, 'Salary must be a positive number'
    
    return True, None
