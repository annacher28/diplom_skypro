COOKIES = {
    "name": "_csrf_csrf_token",
    "value": "nyuPO9gdhPEBCLAJ2TpVKQhidfNKGsijcMsvnDgki9Q"
}

SEARCH_DATA = {
    "movie_title": "Интерстеллар",
    "actor_name": "Леонардо ДиКаприо",
    "advanced_search": {
        "film_name": "Большой",
        "year": "2022"
    }
}

TV_CHANNELS = {
    "channels_button_text": "Телеканалы",
    "first_channel_title": "Первый канал",
    "channel_card_selector": "[data-tid='ChannelCard']"
}

LOCATORS = {
    "advanced_search_button": "//a[@aria-label='Расширенный поиск']",
    "film_name_input": "find_film",
    "year_input": "year",
    "search_button": "//input[@value='поиск' and contains(@onclick, 'MandatoryFieldsFilled')]",
    "search_results_text": "//*[contains(text(), 'Скорее всего, вы ищете:')]",
    "actor_result": "//p[@class='name']/a[text()='Леонардо ДиКаприо']",
    "tv_channels_button": "//span[text()='Телеканалы']",
    "first_channel_button": "//button[@title='Первый канал']"
}