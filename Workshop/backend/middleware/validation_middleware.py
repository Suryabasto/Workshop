from functools import wraps
from flask import request, jsonify
from utils.validators import validate_email, validate_employee_data

def validate_employee(f):
    """Decorator to validate employee data"""
    @wraps(f)
    def decorated(*args, **kwargs):
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'Request body is required'}), 400
        
        # Validate employee data
        is_valid, error_message = validate_employee_data(data)
        if not is_valid:
            return jsonify({'error': error_message}), 400
        
        return f(*args, **kwargs)
    
    return decorated
