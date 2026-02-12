from flask import Blueprint, request, jsonify
from controllers.employee_controller import EmployeeController
from middleware.auth_middleware import token_required
from middleware.validation_middleware import validate_employee

employee_bp = Blueprint('employee', __name__)
employee_controller = EmployeeController()

@employee_bp.route('', methods=['GET'])
@token_required
def get_employees(current_user):
    """Get all employees with optional filters"""
    try:
        department = request.args.get('department')
        role = request.args.get('role')
        search = request.args.get('search')
        
        employees = employee_controller.get_all(department, role, search)
        return jsonify(employees), 200
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@employee_bp.route('/<int:employee_id>', methods=['GET'])
@token_required
def get_employee(current_user, employee_id):
    """Get single employee by ID"""
    try:
        employee = employee_controller.get_by_id(employee_id)
        if not employee:
            return jsonify({'error': 'Employee not found'}), 404
        return jsonify(employee), 200
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@employee_bp.route('', methods=['POST'])
@token_required
@validate_employee
def create_employee(current_user):
    """Create new employee"""
    try:
        data = request.get_json()
        employee = employee_controller.create(data)
        return jsonify(employee), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@employee_bp.route('/<int:employee_id>', methods=['PUT'])
@token_required
@validate_employee
def update_employee(current_user, employee_id):
    """Update existing employee"""
    try:
        data = request.get_json()
        employee = employee_controller.update(employee_id, data)
        if not employee:
            return jsonify({'error': 'Employee not found'}), 404
        return jsonify(employee), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@employee_bp.route('/<int:employee_id>', methods=['DELETE'])
@token_required
def delete_employee(current_user, employee_id):
    """Delete employee"""
    try:
        success = employee_controller.delete(employee_id)
        if not success:
            return jsonify({'error': 'Employee not found'}), 404
        return jsonify({'message': 'Employee deleted successfully'}), 200
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@employee_bp.route('/stats', methods=['GET'])
@token_required
def get_statistics(current_user):
    """Get employee statistics for dashboard"""
    try:
        stats = employee_controller.get_statistics()
        return jsonify(stats), 200
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500
