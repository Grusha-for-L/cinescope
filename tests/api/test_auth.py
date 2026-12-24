import pytest
import requests
from data.auth.register_data import get_register_payload
from data.auth.login_data import get_login_payload


def test_register_user(api_manager):
    data = get_register_payload()
    response = api_manager.auth_api.register_user(data)
    response_data = response.json()

    assert response_data["email"] == data["email"]
    assert "id" in response_data
    assert "USER" in response_data["roles"]


def test_login_user(api_manager):       # тут тест низкоуровневый и нужно проверять непосредственно логин поэтому метод authentificate тут излишен
    user_creds = get_login_payload()
    response = api_manager.auth_api.login_user(user_creds, expected_status=201)
    assert response.json()["user"]["email"] == user_creds["email"]
    assert "accessToken" in response.json()


def test_logout_user(api_manager):
    user_creds = get_login_payload()
    response_login = api_manager.auth_api.authenticate(user_creds)

    refresh_token = response_login['refreshToken']
    assert refresh_token is not None

    api_manager.auth_api.logout_user(expected_status=200)

    response_refresh = api_manager.auth_api.send_request(
        method="GET",
        endpoint="/refresh-tokens",
        data={"refreshToken": refresh_token},
        expected_status=401
    )

    assert response_refresh.status_code == 401


def test_register_timeout(api_manager):
    test_user = get_register_payload()
    with pytest.raises(requests.exceptions.ConnectTimeout):
        api_manager.auth_api.register_user(test_user, timeout=0.0001)



