from flask import Blueprint, request, jsonify
from controllers.auth_controller import AuthController
from middleware.auth_middleware import token_required

auth_bp = Blueprint('auth', __name__)
auth_controller = AuthController()

@auth_bp.route('/login', methods=['POST'])
def login():
    """User login endpoint"""
    try:
        data = request.get_json()
        result = auth_controller.login(data)
        return jsonify(result), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500

@auth_bp.route('/logout', methods=['POST'])
@token_required
def logout(current_user):
    """User logout endpoint"""
    return jsonify({'message': 'Logged out successfully'}), 200

@auth_bp.route('/verify', methods=['GET'])
@token_required
def verify(current_user):
    """Verify token validity"""
    return jsonify({
        'valid': True,
        'user': {
            'id': current_user['id'],
            'username': current_user['username']
        }
    }), 200

@auth_bp.route('/register', methods=['POST'])
def register():
    """User registration endpoint (for initial setup)"""
    try:
        data = request.get_json()
        result = auth_controller.register(data)
        return jsonify(result), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except Exception as e:
        return jsonify({'error': 'Internal server error'}), 500
