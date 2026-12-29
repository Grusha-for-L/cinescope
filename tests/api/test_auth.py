import pytest
import requests
from data.auth.register_data import get_register_payload



def test_register_user(api_manager):
    data = get_register_payload()
    response = api_manager.auth_api.register_user(data)
    response_data = response.json()

    assert response_data["email"] == data["email"]
    assert "id" in response_data
    assert "USER" in response_data["roles"]


def test_login_user(api_manager):
    # 1. Регистрируем НОВОГО пользователя
    user_data = get_register_payload()
    reg_response = api_manager.auth_api.register_user(user_data)
    assert reg_response.status_code == 201, f"Регистрация не удалась: {reg_response.text}"

    # 2. Логинимся с теми же данными
    login_payload = {
        'email': user_data['email'],
        'password': user_data['password']
    }

    response = api_manager.auth_api.login_user(login_payload, expected_status=201)
    response_data = response.json()

    # 3. Проверяем результат
    assert response_data["user"]["email"] == user_data["email"]
    assert "accessToken" in response_data


def test_logout_user(api_manager):
    # 1. Регистрируем НОВОГО пользователя
    user_data = get_register_payload()
    reg_response = api_manager.auth_api.register_user(user_data)
    assert reg_response.status_code == 201, f"Регистрация не удалась: {reg_response.text}"

    # 2. Логинимся и получаем refresh token
    login_data = api_manager.auth_api.authenticate({
        'email': user_data['email'],
        'password': user_data['password']
    })

    refresh_token = login_data['refreshToken']
    assert refresh_token is not None, "Refresh token не получен"

    # 3. Делаем logout
    api_manager.auth_api.logout_user(expected_status=200)

    # 4. Проверяем, что refresh token больше не работает
    response_refresh = api_manager.auth_api.send_request(
        method="GET",
        endpoint="/refresh-tokens",
        data={"refreshToken": refresh_token},
        expected_status=401
    )

    assert response_refresh.status_code == 401


@pytest.mark.skip(
    reason=
           "При полной нагрузке во время общего прогона OS/сеть не всегда укладываются в экстремально малые значения timeout, "
           "что вызывает случайные падения, не связанные с бизнес-логикой API."
)
def test_register_timeout(api_manager):
    test_user = get_register_payload()
    with pytest.raises(requests.exceptions.ConnectTimeout):
        api_manager.auth_api.register_user(test_user, timeout=0.05)



