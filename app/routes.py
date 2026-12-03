from flask import Blueprint, jsonify, request
from sqlalchemy import text
from .extensions import db
from .models import Task

bp = Blueprint('api', __name__)

@bp.get('/health')
def health():
    return jsonify({'status': 'ok'}), 200


@bp.get('/readyz')
def readyz():
    try:
        db.session.execute(text("SELECT 1"))
        return jsonify({'status': 'ok'}), 200
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 503

@bp.get('/api/v1/tasks')
def list_tasks():
    tasks = Task.query.order_by(Task.id).all()
    return jsonify([t.to_dict() for t in tasks]), 200

@bp.post('/api/v1/tasks')
def create_task():
    data = request.get_json(silent=True) or {}
    title = (data.get('title') or '').strip()
    if not title or len(title) > 200:
        return jsonify(error='title is required (max 200 characters)'), 400 
    task = Task(title=title)
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201

        
@bp.get('/api/v1/tasks/<int:task_id>')
def get_task(task_id):
    task = db.get_or_404(Task, task_id)
    return jsonify(task.to_dict()), 200

@bp.put('/api/v1/tasks/<int:task_id>')
def update_task(task_id):

    task = db.get_or_404(Task, task_id)
    data = request.get_json(silent=True) or {}
    print("DATA:", data)
    print("TYPE:", type(data))
    if 'title' in data:
        title = str(data.get('title') or '').strip()
        if not title or len(title) > 200:
            return jsonify(
                error='title is required (max 200 characters)'
            ), 400
        task.title = title

    if 'done' in data:
        if not isinstance(data['done'], bool):
            return jsonify(
                error='done must be a boolean value'
            ), 400
        task.done = data['done']
    db.session.commit()
    return jsonify(task.to_dict()), 200