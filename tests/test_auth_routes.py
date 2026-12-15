
import pytest

from app import create_app
from database import db


# NORMAL TEST FIXTURE (CSRF DISABLED)
@pytest.fixture
def app():
    app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "WTF_CSRF_ENABLED": False
    })

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    return app.test_client()


# REGISTRATION TEST
def test_user_registration(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "test_student",
            "email": "test_student@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["message"] == "Account created successfully"
    assert data["user"]["username"] == "test_student"
    assert data["user"]["email"] == "test_student@example.com"


# LOGIN TEST
def test_user_login(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "login_student",
            "email": "login_student@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "login_student@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["message"] == "Login successful"
    assert data["user"]["email"] == "login_student@example.com"


# USER SESSION TEST
def test_user_session(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "session_student",
            "email": "session_student@example.com",
            "password": "TestPassword123"
        }
    )

    client.post(
        "/api/auth/login",
        json={
            "email": "session_student@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.get("/api/auth/me")

    assert response.status_code == 200

    data = response.get_json()

    assert data["authenticated"] is True
    assert data["user"]["email"] == "session_student@example.com"


# LOGOUT TEST
def test_user_logout(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "logout_student",
            "email": "logout_student@example.com",
            "password": "TestPassword123"
        }
    )

    client.post(
        "/api/auth/login",
        json={
            "email": "logout_student@example.com",
            "password": "TestPassword123"
        }
    )

    response = client.post("/api/auth/logout")

    assert response.status_code == 200
    assert response.get_json()["message"] == "Logout successful"

    session_response = client.get("/api/auth/me")

    assert session_response.get_json()["authenticated"] is False


# DUPLICATE REGISTRATION TEST
def test_duplicate_registration(client):
    user_data = {
        "username": "duplicate_student",
        "email": "duplicate@example.com",
        "password": "TestPassword123"
    }

    first_response = client.post(
        "/api/auth/register",
        json=user_data
    )

    assert first_response.status_code == 201

    second_response = client.post(
        "/api/auth/register",
        json=user_data
    )

    assert second_response.status_code == 409
    assert second_response.get_json()["error"] == (
        "Username or email already exists"
    )


# INVALID LOGIN TEST
def test_invalid_login(client):
    client.post(
        "/api/auth/register",
        json={
            "username": "invalid_login_student",
            "email": "invalid_login@example.com",
            "password": "CorrectPassword123"
        }
    )

    response = client.post(
        "/api/auth/login",
        json={
            "email": "invalid_login@example.com",
            "password": "WrongPassword123"
        }
    )

    assert response.status_code == 401
    assert response.get_json()["error"] == "Invalid email or password"


# MISSING REGISTRATION FIELDS TEST
def test_missing_registration_fields(client):
    response = client.post(
        "/api/auth/register",
        json={
            "username": "incomplete_student"
        }
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "All fields are required"


# PASSWORD HASHING TEST
def test_password_is_hashed(client, app):
    from database.models import User

    client.post(
        "/api/auth/register",
        json={
            "username": "hash_student",
            "email": "hash_student@example.com",
            "password": "TestPassword123"
        }
    )

    with app.app_context():
        user = User.query.filter_by(
            email="hash_student@example.com"
        ).first()

        assert user is not None
        assert user.password != "TestPassword123"
        assert user.check_password("TestPassword123") is True
        assert user.check_password("WrongPassword123") is False


# CSRF PROTECTION TEST FIXTURE
@pytest.fixture
def csrf_client():
    csrf_app = create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
        "WTF_CSRF_ENABLED": True,
        "WTF_CSRF_CHECK_DEFAULT": True
    })

    with csrf_app.app_context():
        db.create_all()

    yield csrf_app.test_client()

    with csrf_app.app_context():
        db.session.remove()
        db.drop_all()


# CSRF TOKEN ENDPOINT TEST
def test_csrf_token_endpoint(csrf_client):
    response = csrf_client.get("/api/auth/csrf-token")

    assert response.status_code == 200

    data = response.get_json()

    assert "csrf_token" in data
    assert data["csrf_token"]


# REGISTRATION WITHOUT CSRF TOKEN TEST
def test_registration_blocked_without_csrf_token(csrf_client):
    response = csrf_client.post(
        "/api/auth/register",
        json={
            "username": "csrf_student",
            "email": "csrf@example.com",
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 400


# REGISTRATION WITH VALID CSRF TOKEN TEST
def test_registration_allowed_with_csrf_token(csrf_client):

    token_response = csrf_client.get("/api/auth/csrf-token")

    assert token_response.status_code == 200

    csrf_token = token_response.get_json()["csrf_token"]

    response = csrf_client.post(
        "/api/auth/register",
        json={
            "username": "secure_student",
            "email": "secure@example.com",
            "password": "TestPassword123"
        },
        headers={
            "X-CSRFToken": csrf_token
        }
    )

    assert response.status_code == 201
    assert response.get_json()["message"] == "Account created successfully"
