from models.employee_model import EmployeeModel
from datetime import datetime

class EmployeeController:
    """Employee controller"""
    
    def __init__(self):
        self.employee_model = EmployeeModel()
    
    def get_all(self, department=None, role=None, search=None):
        """Get all employees with optional filters"""
        employees = self.employee_model.find_all(department, role, search)
        return {
            'count': len(employees),
            'employees': employees
        }
    
    def get_by_id(self, employee_id):
        """Get employee by ID"""
        return self.employee_model.find_by_id(employee_id)
    
    def create(self, data):
        """Create new employee"""
        # Extract and validate data
        name = data.get('name')
        email = data.get('email')
        department = data.get('department')
        role = data.get('role')
        hire_date = data.get('hire_date')
        salary = data.get('salary')
        
        # Basic validation (more detailed validation in middleware)
        if not all([name, email, department, role, hire_date, salary]):
            raise ValueError('All fields are required')
        
        # Check if email already exists
        existing = self.employee_model.find_by_email(email)
        if existing:
            raise ValueError('Email already exists')
        
        # Create employee
        employee_id = self.employee_model.create(
            name, email, department, role, hire_date, salary
        )
        
        # Return created employee
        return self.employee_model.find_by_id(employee_id)
    
    def update(self, employee_id, data):
        """Update existing employee"""
        # Check if employee exists
        existing = self.employee_model.find_by_id(employee_id)
        if not existing:
            return None
        
        # Check if email is being changed and is unique
        email = data.get('email')
        if email and email != existing['email']:
            email_exists = self.employee_model.find_by_email(email)
            if email_exists:
                raise ValueError('Email already exists')
        
        # Update employee
        success = self.employee_model.update(
            employee_id,
            data.get('name'),
            data.get('email'),
            data.get('department'),
            data.get('role'),
            data.get('hire_date'),
            data.get('salary')
        )
        
        if success:
            return self.employee_model.find_by_id(employee_id)
        return None
    
    def delete(self, employee_id):
        """Delete employee"""
        return self.employee_model.delete(employee_id)
    
    def get_statistics(self):
        """Get employee statistics for dashboard"""
        stats = self.employee_model.get_statistics()
        return stats
