API_HEADERS = {
    "Content-Type": "application/json",
    "X-API-KEY": "ec6dc3fc-2013-4aa4-9357-c769bffcbec4"
}

TEST_FILM_ID = 301

SEARCH_KEYWORDS = {
    "valid": "Беспринципные",
    "invalid": "?:;:%№",
    "empty": ""
}

API_ENDPOINTS = {
    "film_by_id": "/v2.2/films/{id}",
    "search_by_keyword": "/v2.1/films/search-by-keyword",
    "top_films": "/v2.2/films/top"
}

TOP_FILM_TYPES = {
    "TOP_250_BEST_FILMS": "TOP_250_BEST_FILMS"
}
