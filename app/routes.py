from flask import Blueprint, request, jsonify
from . import models
from .utils import hash_password, verify_password

user_bp = Blueprint('user', __name__)

@user_bp.route('/')
def health_check():
    return jsonify({"message": "User Management System"}), 200

@user_bp.route('/users', methods=['GET'])
def get_all_users():
    users = models.fetch_all_users()
    return jsonify([dict(u) for u in users]), 200

@user_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = models.fetch_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify(dict(user)), 200

@user_bp.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data or not all(k in data for k in ['name', 'email', 'password']):
        return jsonify({"error": "Missing required fields"}), 400

    hashed_pwd = hash_password(data['password'])
    try:
        models.create_user(data['name'], data['email'], hashed_pwd)
        return jsonify({"message": "User created successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@user_bp.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    if not data or not all(k in data for k in ['name', 'email']):
        return jsonify({"error": "Missing required fields"}), 400

    try:
        models.update_user(user_id, data['name'], data['email'])
        return jsonify({"message": "User updated successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@user_bp.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    try:
        models.delete_user(user_id)
        return jsonify({"message": "User deleted successfully"}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@user_bp.route('/search', methods=['GET'])
def search_users():
    name = request.args.get('name')
    if not name:
        return jsonify({"error": "Name parameter is required"}), 400

    users = models.search_users_by_name(name)
    return jsonify([dict(u) for u in users]), 200

@user_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not all(k in data for k in ['email', 'password']):
        return jsonify({"error": "Missing required fields"}), 400

    user = models.authenticate_user(data['email'])
    if user and verify_password(data['password'], user['password']):
        return jsonify({"status": "success", "user_id": user['id']}), 200
    else:
        return jsonify({"status": "failed"}), 401
