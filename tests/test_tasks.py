import pytest

from app import create_app
from tests.test_config import TestConfig

@pytest.fixture
def client():
    app = create_app(TestConfig)
    return app.test_client()

def test_health(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}

def test_readyz(client):
    response = client.get('/readyz')
    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}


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

                                                  