# Тест на создание фильма без обязательного поля
def test_create_movie_without_required_fields(authenticated_admin, movie_payload):
    admin_info, api_manager = authenticated_admin
    invalid_movie_payload = movie_payload.copy()
    del invalid_movie_payload['name']

    response = api_manager.movies_api.register_new_movie(invalid_movie_payload, expected_status=400)
    response_data = response.json()

    assert response_data["error"] == "Bad Request"


# Тест на получение несуществующего фильма
def test_get_nonexistent_movie(api_manager): #(404)
    fake_movie_id = 99999999

    response = api_manager.movies_api.get_movie_by_id(fake_movie_id, expected_status=404)
    response_data = response.json()

    assert response_data["error"] == "Not Found"


# Тест на заперт создания фильма под обычным пользователем
def test_create_movie_by_user(authenticated_user, movie_payload):
    user_info, api_manager = authenticated_user

    response = api_manager.movies_api.register_new_movie(movie_payload, expected_status=403)
    response_data = response.json()

    assert response_data["error"] == "Forbidden"


# Тест на запрет создания дубля фильма
def test_create_movie_with_duplicate_name(authenticated_admin, movie_payload):
    admin_info, api_manager = authenticated_admin
    new_movie_data = movie_payload.copy()

    response_1 = api_manager.movies_api.register_new_movie(new_movie_data)
    response_1_data = response_1.json()

    # Проверяем, что фильм создан
    assert response_1.status_code == 201
    assert response_1_data["name"] == new_movie_data["name"]
    assert "id" in response_1_data

    response_2 = api_manager.movies_api.register_new_movie(new_movie_data, expected_status=409)
    response_2_data = response_2.json()

    assert response_2_data["error"] == "Conflict"




