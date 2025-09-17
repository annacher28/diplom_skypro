import unittest
import allure
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support import expected_conditions as EC
from config import BASE_URL, DRIVER_WAIT_TIMEOUT
from dopfile.test_data_ui import COOKIES, SEARCH_DATA, TV_CHANNELS, LOCATORS

class KinopoiskUITests(unittest.TestCase):

    def setUp(self):
        chrome_options = Options()
        chrome_options.add_argument("--start-maximized")
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, DRIVER_WAIT_TIMEOUT)

    def tearDown(self):
        self.driver.quit()

    @allure.step("Открытие главной страницы")
    def open_main_page(self):
        """Открывает главную страницу и добавляет cookie"""
        self.driver.get(BASE_URL)
        self.driver.add_cookie(COOKIES)
        self.driver.refresh()

    @allure.step("Поиск фильма: {movie_title}")
    def search_movie(self, movie_title: str):
        """Выполняет поиск указанного фильма"""
        search_input = self.wait.until(
            EC.element_to_be_clickable((By.NAME, "kp_query"))
        )
        search_input.clear()
        search_input.send_keys(movie_title)
        search_input.send_keys(Keys.ENTER)

    def test_search_movie(self):
        """Тест поиска фильма и проверки результатов"""
        with allure.step("Открыть главную страницу"):
            self.open_main_page()
        
        with allure.step(f"Выполнить поиск фильма {SEARCH_DATA['movie_title']}"):
            self.search_movie(SEARCH_DATA['movie_title'])
        
        with allure.step("Проверить результаты поиска"):
            result_text = self.driver.find_element(
                By.XPATH, "//*[contains(text(), 'Результаты поиска')]"
            )
            assert result_text.is_displayed()

    def test_search_movie_with_filter(self):
        """Тест поиска с фильтрацией"""
        with allure.step("Открыть главную страницу"):
            self.open_main_page()
        
        with allure.step("Открыть расширенный поиск"):
            search_filter = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, LOCATORS["advanced_search_button"]))
            )
            search_filter.click()
        
        with allure.step("Ввести название фильма для поиска"):
            element1 = self.wait.until(EC.element_to_be_clickable((By.ID, LOCATORS["film_name_input"])))
            element1.click()
            element1.send_keys(SEARCH_DATA["advanced_search"]["film_name"])

        with allure.step("Ввести год выпуска"):
            element2 = self.wait.until(EC.element_to_be_clickable((By.ID, LOCATORS["year_input"])))
            element2.click()
            element2.send_keys(SEARCH_DATA["advanced_search"]["year"])

        with allure.step("Выполнить поиск"):
            element3 = self.wait.until(EC.element_to_be_clickable((By.XPATH, LOCATORS["search_button"])))
            element3.click()
        
        with allure.step("Проверить результаты поиска"):
            result_text = self.wait.until(
                EC.presence_of_element_located((By.XPATH, LOCATORS["search_results_text"]))
            )
            assert result_text.is_displayed(), "Не найдено ни одного фильма"

    def test_search_actor(self):
        """Тест поиск актера"""
        with allure.step("Открыть главную страницу"):
            self.open_main_page()
        
        with allure.step(f"Выполнить поиск актера {SEARCH_DATA['actor_name']}"):
            search_input = self.wait.until(
                EC.element_to_be_clickable((By.NAME, "kp_query"))
            )
            search_input.send_keys(SEARCH_DATA["actor_name"])
            search_input.send_keys(Keys.ENTER)   

        with allure.step("Проверить наличие актера в результатах"):
            result_text = self.wait.until(
                EC.presence_of_element_located((By.XPATH, LOCATORS["actor_result"]))
            )
            assert result_text.is_displayed(), "Актер не найден в результатах"

    def test_search_TV(self):
        """Тест отображения телеканалов"""
        with allure.step("Открыть главную страницу"):
            self.open_main_page()
    
        with allure.step("Перейти к телеканалам"):
            element4 = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, LOCATORS["tv_channels_button"]))
            )
            element4.click()
    
        with allure.step("Дождаться загрузки карточек каналов"):
            self.wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, TV_CHANNELS["channel_card_selector"])),
                "Карточки каналов не загрузились"
            )
        
        with allure.step("Проверить наличие Первого канала"):
            result_text = self.wait.until(
                EC.presence_of_element_located((By.XPATH, LOCATORS["first_channel_button"])),
                "Первый канал не найден"
            )
            assert result_text.is_displayed(), "Первый канал не отображается"