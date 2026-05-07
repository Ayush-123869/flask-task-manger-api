from flask import Blueprint, jsonify

main = Blueprint('main', __name__)

@main.route('/')
def index():
    return jsonify({
        "success": True,
        "message": "Welcome to the Task Manager API! Please use /api/auth or /api/tasks endpoints."
    }), 200

@main.route('/health')
def health_check():
    return jsonify({"status": "healthy"}), 200
