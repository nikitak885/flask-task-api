import pytest

from app import create_app, db
from tests.test_config import TestConfig
from unittest.mock import patch

@pytest.fixture
def app():
    app = create_app(TestConfig)
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

#test for health and readyz endpoints
def test_health(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}

def test_readyz(client):
    response = client.get('/readyz')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}

def test_readyz_database_error(client):
    with patch(
        'app.routes.db.session.execute', side_effect=Exception('Database Connection Error')
    ):
        response = client.get('readyz')
    assert response.status_code == 503

    data = response.get_json()
    assert data['status'] == 'error'
    assert 'Database Connection Error' in data['message']



#test for create_task endpoint
def test_create_task_invalid_title(client):
    response = client.post('/api/v1/tasks', json={'title': ''})
    assert response.status_code == 400
    assert response.get_json() == {'error': 'title is required (max 200 characters)'}

    long_title = 'a' * 201
    response = client.post('/api/v1/tasks', json={'title': long_title})
    assert response.status_code == 400
    assert response.get_json() == {'error': 'title is required (max 200 characters)'}

def test_create_task_missing_title(client):
    response = client.post('/api/v1/tasks', json={})
    assert response.status_code == 400
    assert response.get_json() == {'error': 'title is required (max 200 characters)'}

def test_create_task_whitespace_title(client):
    response = client.post('/api/v1/tasks', json={'title': '   '})
    assert response.status_code == 400
    assert response.get_json() == {'error': 'title is required (max 200 characters)'}


#test for list_tasks endpoint
def test_list_tasks_empty(client):
    response = client.get('/api/v1/tasks')
    assert response.status_code == 200
    assert response.get_json() == []

def test_list_tasks_success(client):
    response1 = client.post('/api/v1/tasks', json={'title': 'Learn Python'})
    assert response1.status_code == 201

    response2 = client.post('/api/v1/tasks', json={'title': 'Learn Flask'})
    assert response2.status_code == 201

    response = client.get('/api/v1/tasks')
    assert response.status_code == 200

    data = response.get_json()
    assert len(data) == 2
    assert data[0]['title'] == 'Learn Python'   
    assert data[1]['title'] == 'Learn Flask'

def test_list_tasks_return_json(client):
    response = client.get('/api/v1/tasks')
    assert response.status_code == 200
    assert response.is_json

def test_list_tasks_multiple_tasks(client):
    titles = ['Python', 'Flask', 'FastAPI', 'Django']
    for title in titles:
        response = client.post('/api/v1/tasks', json={'title': title})
    response = client.get('/api/v1/tasks')
    assert response.status_code == 200
    data = response.get_json()
    assert len(data) ==  4
    actutal_titles = [task['title'] for task in data]
    assert actutal_titles == titles


#test for get_task_id endpoint
def test_get_task_success(client):
    response = client.post('/api/v1/tasks', json={'title': 'Learn Python'})
    
    assert response.status_code == 201

    task_id = response.get_json()['id']
    response = client.get(f'/api/v1/tasks/{task_id}')

    assert response.status_code == 200

    data = response.get_json()

    assert data['id'] == task_id
    assert data['title'] == 'Learn Python'


def test_get_task_not_found(client):
    response = client.get('/api/v1/tasks/9999')

    assert response.status_code == 404

def test_get_task_invalid_id(client):
    response = client.get('/api/v1/tasks/abc')

    assert response.status_code == 404

def test_get_task_zero_id(client):
    response = client.get('/api/v1/tasks/0')

    assert response.status_code == 404

def test_get_task_negative_id(client):
    response = client.get('/api/v1/tasks/-1')

    assert response.status_code == 404


#test for update_task endpoints
def test_update_task_success(client):
    response = client.post('/api/v1/tasks', json={'title': 'Learn Python'})
    assert response.status_code == 201

    task_id = response.get_json()['id']
    response = client.put(f'/api/v1/tasks/{task_id}', json={'title': 'Learn Flask', 'done': True})

    assert response.status_code == 200

    data = response.get_json()

    assert data['id'] == task_id
    assert data['title'] == 'Learn Flask'
    assert data['done'] is True

def test_update_task_invalid_title(client):
    response = client.post('/api/v1/tasks', json={'title': 'Learn Python'})
    assert response.status_code == 201

    task_id = response.get_json()['id']
    response = client.put(f'/api/v1/tasks/{task_id}', json={'title': ''})

    assert response.status_code == 400
    assert response.get_json() == {'error': 'title is required (max 200 characters)'}

    long_title = 'a' * 201
    response = client.put(f'/api/v1/tasks/{task_id}', json={'title': long_title})

    assert response.status_code == 400
    assert response.get_json() == {'error': 'title is required (max 200 characters)'}

def test_update_task_invalid_done(client):
    response = client.post('/api/v1/tasks', json={'title': 'Learn Python'})
    assert response.status_code == 201

    task_id = response.get_json()['id']
    response = client.put(f'/api/v1/tasks/{task_id}', json={'done': 'not_a_boolean'})

    assert response.status_code == 400
    assert response.get_json() == {'error': 'done must be a boolean value'}

def test_update_task_not_found(client):
    response = client.put('/api/v1/tasks/9999', json={'title': 'Learn Flask', 'done': True})

    assert response.status_code == 404

def test_update_task_invalid_id(client):
    response = client.put('/api/v1/tasks/abc', json={'title': 'Learn Flask', 'done': True})

    assert response.status_code == 404

                                               