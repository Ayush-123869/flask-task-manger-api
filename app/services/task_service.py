from app.models.task import Task
from app.extensions import db
from datetime import datetime

class TaskService:
    @staticmethod
    def create_task(user_id, data):
        if not data or not data.get('title'):
            return None, "Title is required"
            
        # Parse due_date if provided
        due_date = None
        if data.get('due_date'):
            try:
                due_date = datetime.fromisoformat(data['due_date'].replace('Z', '+00:00'))
            except ValueError:
                return None, "Invalid due_date format. Use ISO format."
                
        new_task = Task(
            title=data['title'],
            description=data.get('description', ''),
            priority=data.get('priority', 'medium'),
            due_date=due_date,
            user_id=user_id
        )
        
        db.session.add(new_task)
        db.session.commit()
        return new_task, None

    @staticmethod
    def get_all_tasks(user_id, page=1, per_page=10, completed=None, sort_by='created_at', sort_order='desc'):
        from sqlalchemy import case
        
        query = Task.query.filter_by(user_id=user_id)
        
        # Filtering
        if completed is not None:
            if completed.lower() in ['true', '1', 't', 'y', 'yes']:
                query = query.filter_by(completed=True)
            elif completed.lower() in ['false', '0', 'f', 'n', 'no']:
                query = query.filter_by(completed=False)
                
        # Sorting
        if sort_by == 'priority':
            # Custom sorting for priority strings
            sort_column = case(
                (Task.priority == 'high', 1),
                (Task.priority == 'medium', 2),
                (Task.priority == 'low', 3),
                else_=4
            )
        else:
            sort_column = getattr(Task, sort_by, Task.created_at)

        if sort_order.lower() == 'asc':
            query = query.order_by(sort_column.asc())
        else:
            query = query.order_by(sort_column.desc())
            
        # Pagination
        paginated_tasks = query.paginate(page=page, per_page=per_page, error_out=False)
        
        return {
            'tasks': [task.to_dict() for task in paginated_tasks.items],
            'total': paginated_tasks.total,
            'pages': paginated_tasks.pages,
            'current_page': paginated_tasks.page,
            'per_page': paginated_tasks.per_page,
            'has_next': paginated_tasks.has_next,
            'has_prev': paginated_tasks.has_prev
        }

    @staticmethod
    def get_task_by_id(task_id, user_id):
        return Task.query.filter_by(id=task_id, user_id=user_id).first()

    @staticmethod
    def update_task(task_id, user_id, data):
        task = TaskService.get_task_by_id(task_id, user_id)
        if not task:
            return None, "Task not found"
            
        if 'title' in data:
            if not data['title']:
                return None, "Title cannot be empty"
            task.title = data['title']
            
        if 'description' in data:
            task.description = data['description']
            
        if 'priority' in data:
            task.priority = data['priority']
            
        if 'due_date' in data:
            if data['due_date'] is None:
                task.due_date = None
            else:
                try:
                    task.due_date = datetime.fromisoformat(data['due_date'].replace('Z', '+00:00'))
                except ValueError:
                    return None, "Invalid due_date format. Use ISO format."
                    
        if 'completed' in data:
            task.completed = bool(data['completed'])
            
        db.session.commit()
        return task, None

    @staticmethod
    def delete_task(task_id, user_id):
        task = TaskService.get_task_by_id(task_id, user_id)
        if not task:
            return False, "Task not found"
            
        db.session.delete(task)
        db.session.commit()
        return True, None

    @staticmethod
    def mark_completed(task_id, user_id):
        task = TaskService.get_task_by_id(task_id, user_id)
        if not task:
            return None, "Task not found"
            
        task.completed = True
        db.session.commit()
        return task, None
