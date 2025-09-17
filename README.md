# 🎬 Тестирование Kinopoisk API и UI

## 📌 Описание проекта
Проект включает автоматизированные тесты для проверки **API** и **UI** сервиса [Kinopoisk](https://www.kinopoisk.ru).  
Тесты покрывают сценарии поиска фильмов, работы с топ-списками, валидацию данных, а также функциональность веб-интерфейса.

- **API-тесты** написаны с использованием `pytest` + `allure`.
- **UI-тесты** реализованы на базе `unittest` + `selenium` + `allure`.

## 📂 Структура проекта

Diplom_skypro/
│
├── dopfile/
│ ├── test_data_api.py # Тестовые данные и эндпоинты для API
│ ├── test_data_ui.py # Тестовые данные и локаторы для UI
│
├── tests/
│ ├── test_api.py # API тесты (pytest + allure)
│ ├── test_ui.py # UI тесты (unittest + selenium + allure)
│
├── config.py # Конфигурация проекта (базовые URL, таймауты и т.д.)
├── requirements.txt # Список зависимостей
└── README.md # Описание проекта

## 🚀 Запуск тестов
```bash 
pytest -s -v --alluredir=allure-results tests/test_api.py
pytest -s -v --alluredir=allure-results tests/test_ui.py
```
### Установка зависимостей
```bash
pip install -r requirements.txt
```
### Генерация Allure-отчёта
```bash 
allure serve allure-results 
```
## 🔗 Финальный проект
https://annacher28.yonote.ru/share/547f77fd-3fc8-42c5-b29c-98b4c8130b52/doc/test-plan-N8lnbFlVMx