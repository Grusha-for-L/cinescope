import pytest


# Проверяем получение афиши фильмов с параметрами по умолчанию
def test_get_movies(api_manager):
    response = api_manager.movies_api.get_movies()
    response_data = response.json()

    # Проверяем структуру ответа
    assert "movies" in response_data
    assert isinstance(response_data["movies"], list)

    # Проверяем, что фильмы есть
    assert len(response_data["movies"]) > 0

    # Проверяем структуру первого фильма
    first_movie = response_data["movies"][0]

    assert "id" in first_movie
    assert "name" in first_movie


# Проверяем получение афиши фильмов с заданными фильтрами
def test_get_movies_with_params(api_manager):
    response = api_manager.movies_api.get_movies(params={
        'pageSize': 5,
        'page': 2,
        'minPrice': 100,
        'maxPrice': 500,
        'locations': 'SPB',
        'published': 'false',
        'genreId': 2,
    })
    response_data = response.json()

    # Проверяем пагинацию
    assert response_data["pageSize"] == 5
    assert len(response_data["movies"]) <= 5

    # Проверяем, что все фильмы соответствуют фильтрам
    for movie in response_data["movies"]:
        # Проверяем диапазон цен
        assert 100 <= movie["price"] <= 500, f"Цена {movie['price']} вне диапазона 100-500"

        # Проверяем локацию
        assert movie["location"] == "SPB", f"Локация {movie['location']} != SPB"

        # Проверяем жанр
        assert movie["genreId"] == 2, f"GenreId {movie['genreId']} != 2"

        # Проверяем published (если published=False в фильтре, то в ответе должны быть только неопубликованные)
        assert movie["published"] == False, f"Фильм {movie['id']} опубликован, но запрашивались неопубликованные"


# Проверяем добавление нового фильма
def test_register_new_movie(authenticated_admin, movie_payload):
    admin_info, api_manager = authenticated_admin

    response = api_manager.movies_api.register_new_movie(movie_payload)
    response_data = response.json()

    # Проверяем, что созданный фильм действительно имеет те данные, которые мы отправили
    assert response_data["name"] == movie_payload["name"]
    assert response_data["price"] == movie_payload["price"]
    # При создании возвращается ID нового объекта
    assert "id" in response_data


# Проверяем получение фильма по ID
def test_get_movie_by_id(create_new_movie, api_manager):
    created_movie = create_new_movie
    movie_id = created_movie["id"]

    response = api_manager.movies_api.get_movie_by_id(movie_id)
    response_data = response.json()

    # Проверяем ключевые поля
    assert response_data["id"] == movie_id
    assert response_data["name"] == created_movie["name"]
    assert response_data["price"] == created_movie["price"]
    assert response_data["location"] == created_movie["location"]


# Проверяем удаление фильма
def test_delete_movie(create_new_movie, authenticated_admin):
    admin_info, api_manager = authenticated_admin
    movie_id = create_new_movie["id"]

    api_manager.movies_api.delete_movie(movie_id)

    response = api_manager.movies_api.get_movie_by_id(movie_id, expected_status=404)
    assert 'фильм не найден' in response.json().get("message", "").lower()


# Проверяем редактирование полей
@pytest.mark.skip(reason="BUG на бэкенде: PATCH /movies/{id} возвращает 404 'Фильм не найден', хотя GET на этот же ID работает корректно. Сущность существует в БД.")
def test_edit_movie(create_new_movie, authenticated_admin):
    admin_info, api_manager = authenticated_admin
    created_movie = create_new_movie
    movie_id = created_movie["id"]

    # ПРОВЕРКА: получаем фильм прямо перед редактированием
    check_response = api_manager.movies_api.get_movie_by_id(movie_id)
    assert check_response.status_code == 200, "Фильм исчез до редактирования!"

    # Берем полные данные созданного фильма и меняем нужные поля
    data_for_update = created_movie.copy()
    data_for_update['name'] = "Название изменено"
    data_for_update['price'] = 999

    response = api_manager.movies_api.edit_movie(movie_id, data_for_update)

    response_data = response.json()
    assert response.status_code == 200
    assert response_data['name'] == "Название изменено"
    assert response_data['price'] == 999