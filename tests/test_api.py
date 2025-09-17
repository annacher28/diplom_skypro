import requests
import allure
from config import API_BASE_URL
from dopfile.test_data_api import API_HEADERS, TEST_FILM_ID, SEARCH_KEYWORDS, API_ENDPOINTS, TOP_FILM_TYPES


@allure.feature("API Tests")
class TestKinopoiskAPI:

    @allure.step("Выполнить GET запрос к {url}")
    def _make_get_request(self, url: str, params: dict = None) -> dict:
        """Выполняет GET запрос и возвращает JSON ответ"""
        response = requests.get(url, headers=API_HEADERS, params=params)
        response.raise_for_status()
        return response.json()

    @allure.step("Поиск фильма по ID: {film_id}")
    def test_search_film_by_valid_id(self, film_id=TEST_FILM_ID):
        """Поиск фильма с конкретным ID"""
        url = f"{API_BASE_URL}{API_ENDPOINTS['film_by_id'].format(id=film_id)}"

        with allure.step("Получить данные о фильме"):
            data = self._make_get_request(url)

        with allure.step("Проверить данные фильма"):
            assert data["kinopoiskId"] == film_id
            assert "nameRu" in data

    @allure.step("Поиск фильма по ключевому слову: {keyword}")
    def test_search_film_by_title(self, keyword=SEARCH_KEYWORDS["valid"]):
        """Поиск фильма по названию"""
        url = f"{API_BASE_URL}{API_ENDPOINTS['search_by_keyword']}"
        params = {"keyword": keyword}

        with allure.step("Выполнить поиск"):
            data = self._make_get_request(url, params)

        with allure.step("Проверить результаты поиска"):
            assert "films" in data
            assert len(data["films"]) > 0

            film_names = [film.get("nameRu", "") for film in data["films"]]
            assert any("беспринципные" in name.lower() for name in film_names)
 
    @allure.step("Получение топ-250 фильмов")
    def test_get_top_films(self):
        """Получить топ-250 фильмов"""
        url = f"{API_BASE_URL}{API_ENDPOINTS['top_films']}"
        params = {"type": TOP_FILM_TYPES["TOP_250_BEST_FILMS"], "page": 1}

        with allure.step("Получить топ фильмов"):
            data = self._make_get_request(url, params)

        with allure.step("Проверить структуру ответа"):
            assert "pagesCount" in data
            assert "films" in data
            assert len(data["films"]) > 0

    @allure.step("Поиск фильма по символам: {keyword}")
    def test_search_film_by_symbols(self, keyword=SEARCH_KEYWORDS["invalid"]):
        """Поиск фильма по названию из символов"""
        url = f"{API_BASE_URL}{API_ENDPOINTS['search_by_keyword']}"
        params = {"keyword": keyword}

        with allure.step("Выполнить поиск"):
            data = self._make_get_request(url, params)

        with allure.step("Проверить результаты поиска"):
            assert "films" in data
            assert len(data["films"]) == 0

    @allure.step("Поиск фильма с пустым ключевым словом")
    def test_search_film_empty_keyword(self, keyword=SEARCH_KEYWORDS["empty"]):
        """Поиск фильма с пустым значением параметра ключевого слова"""
        url = f"{API_BASE_URL}{API_ENDPOINTS['search_by_keyword']}"
        params = {"keyword": keyword}

        with allure.step("Выполнить поиск"):
            data = self._make_get_request(url, params)

        with allure.step("Проверить структуру ответа"):
            assert "films" in data
