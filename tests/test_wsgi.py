from flask import Flask
from wsgi import app

def test_wsgi_app_exists():
    assert app is not None

def test_wsgi_app_is_flask_instance():
    assert isinstance(app, Flask)

def test_wsgi_app_has_config():
    assert app.config is not None

def test_wsgi_app_has_routes():
    routes = [rule.rule for rule in app.url_map.iter_rules()]

    assert '/health' in routes
    assert '/readyz' in routes

def test_wsgi_health_endpoint():
    client  = app.test_client()

    response = client.get('/health')

    assert response.status_code == 200
    assert response.get_json() == {'status': 'ok'}