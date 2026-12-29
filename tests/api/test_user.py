from data.auth.register_data import get_register_payload


def test_get_user_info(authenticated_user):
    user_info, api_manager = authenticated_user
    response_get = api_manager.user_api.get_current_user()

    assert response_get.json()["email"] == user_info["email"]


def test_get_user_info_unauthenticate(unauthenticated_user):
    response_get = unauthenticated_user.user_api.get_current_user(expected_status=401)

    assert "Unauthorized" in response_get.json().get("message", "")


def test_delete_users(authenticated_admin):
    admin_info, api_manager = authenticated_admin

    # Создаём нескольких пользователей для удаления
    user1 = api_manager.auth_api.register_user(get_register_payload()).json()
    user2 = api_manager.auth_api.register_user(get_register_payload()).json()
    user3 = api_manager.auth_api.register_user(get_register_payload()).json()

    user_ids = (
        user1['id'],
        user2['id'],
        user3['id']
    )

    response = api_manager.user_api.delete_users(*user_ids, expected_status=200)

    for user_id in user_ids:
        response = api_manager.user_api.get_user_info(user_id, expected_status=200)

        # API возвращает 200 с пустым телом для удалённых пользователей
        assert response.json() == {}, f"Ожидался пустой ответ для {user_id}, но получено: {response.json()}"
