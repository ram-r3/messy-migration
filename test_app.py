import pytest
# Import the app factory from the top-level app.py file
from app import create_app

@pytest.fixture
def app():
    # Create a test app instance
    app = create_app()
    app.config['TESTING'] = True
    yield app

@pytest.fixture
def client(app):
    return app.test_client()

def test_health_check(client):
    res = client.get('/')
    assert res.status_code == 200
    assert b"User Management System" in res.data