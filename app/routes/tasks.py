from flask import Blueprint, request
from app.services.task_service import TaskService
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.utils.responses import success_response, error_response

tasks = Blueprint('tasks', __name__)

@tasks.route('/', methods=['GET'])
@jwt_required()
def get_tasks():
    current_user_id = get_jwt_identity()
    
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 10, type=int)
    completed = request.args.get('completed', type=str)
    sort_by = request.args.get('sort_by', 'created_at', type=str)
    sort_order = request.args.get('sort_order', 'desc', type=str)
    
    tasks_data = TaskService.get_all_tasks(
        user_id=current_user_id,
        page=page,
        per_page=per_page,
        completed=completed,
        sort_by=sort_by,
        sort_order=sort_order
    )
    return success_response(message='Tasks retrieved successfully', data=tasks_data)

@tasks.route('/', methods=['POST'])
@jwt_required()
def create_task():
    data = request.get_json()
    current_user_id = get_jwt_identity()
    
    task, error = TaskService.create_task(current_user_id, data)
    if error:
        return error_response(error, 400)
        
    return success_response(message='Task created successfully', data=task.to_dict(), status_code=201)

@tasks.route('/<string:task_id>', methods=['GET'])
@jwt_required()
def get_task(task_id):
    current_user_id = get_jwt_identity()
    task = TaskService.get_task_by_id(task_id, current_user_id)
    
    if not task:
        return error_response('Task not found', 404)
        
    return success_response(message='Task retrieved successfully', data=task.to_dict())

@tasks.route('/<string:task_id>', methods=['PUT'])
@jwt_required()
def update_task(task_id):
    data = request.get_json()
    current_user_id = get_jwt_identity()
    
    task, error = TaskService.update_task(task_id, current_user_id, data)
    if error:
        status_code = 404 if error == "Task not found" else 400
        return error_response(error, status_code)
        
    return success_response(message='Task updated successfully', data=task.to_dict())

@tasks.route('/<string:task_id>', methods=['DELETE'])
@jwt_required()
def delete_task(task_id):
    current_user_id = get_jwt_identity()
    success, error = TaskService.delete_task(task_id, current_user_id)
    
    if error:
        return error_response(error, 404)
        
    return success_response(message='Task deleted successfully')

@tasks.route('/<string:task_id>/complete', methods=['PATCH'])
@jwt_required()
def complete_task(task_id):
    current_user_id = get_jwt_identity()
    task, error = TaskService.mark_completed(task_id, current_user_id)
    
    if error:
        return error_response(error, 404)
        
    return success_response(message='Task marked as complete', data=task.to_dict())
