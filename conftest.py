import pytest
import requests
from clients.api_manager import ApiManager
from data.auth.register_data import get_register_payload
from data.auth.login_data import get_admin_payload


@pytest.fixture(scope='session')  # создание и удаление сессии в базовой фикстуре
def session():
    session = requests.Session()
    yield session
    session.close()


@pytest.fixture(scope="function")
def api_manager(session):
    return ApiManager(session)


@pytest.fixture(scope="session")
def unauthenticated_user(session):
    session = requests.Session()
    yield ApiManager(session)
    session.close()


@pytest.fixture(scope="function")
def authenticated_user(session, api_manager):
    user_data = get_register_payload()

    response_register = api_manager.auth_api.register_user(user_data)
    assert response_register.status_code == 201, "Регистрация не удалась"

    register_response_json = response_register.json()
    register_user_info = {
        'id': register_response_json['id'],
        'email': register_response_json['email']
    }

    response_authenticate = api_manager.auth_api.authenticate({'email': user_data['email'], 'password': user_data['password']})

    return register_user_info


@pytest.fixture(scope="function")
def authenticated_admin(session):
    api_manager = ApiManager(session)

    admin_data = get_admin_payload()
    api_manager.auth_api.authenticate({
        "email": admin_data["email"],
        "password": admin_data["password"]
    })

    return {"email": admin_data["email"], "id": ...}, api_manager
