from flask import Blueprint
from werkzeug.exceptions import HTTPException
from app.utils.responses import error_response

errors_bp = Blueprint('errors', __name__)

@errors_bp.app_errorhandler(400)
def bad_request_error(error):
    return error_response('Bad request', 400)

@errors_bp.app_errorhandler(401)
def unauthorized_error(error):
    return error_response('Unauthorized access', 401)

@errors_bp.app_errorhandler(404)
def not_found_error(error):
    return error_response('Resource not found', 404)

@errors_bp.app_errorhandler(422)
def unprocessable_entity_error(error):
    return error_response('Validation error', 422)

@errors_bp.app_errorhandler(500)
def internal_server_error(error):
    return error_response('An unexpected error occurred on the server', 500)

@errors_bp.app_errorhandler(Exception)
def handle_generic_exception(e):
    if isinstance(e, HTTPException):
        return error_response(e.description, e.code)
    # Log the actual exception here for debugging
    return error_response('An unexpected error occurred', 500)
