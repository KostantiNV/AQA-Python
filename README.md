# Saucedemo UI Tests

Автоматизированные UI-тесты для сайта [https://www.saucedemo.com/](https://www.saucedemo.com/) с использованием Selenium, pytest и Allure.

## Требования

- Docker

## Сборка и запуск

1. Соберите Docker-образ:

bash
docker build -t saucedemo-tests

2. Запустите тесты:

bash
docker run --rm saucedemo-tests

3. (Опционально) Сохраните результаты Allure:

bash
docker run --rm -v $(pwd)/allure-results:/app/allure-results saucedemo-tests

4. После этого можно просмотреть отчёт через Allure CLI:

bash
allure serve ./allure-results

Структура

    test_saucedemo_login.py — тесты с использованием Page Object.
    conftest.py — фикстура WebDriver.
    get_chromedriver.py — скрипт для автоматической установки совместимого ChromeDriver.
    requirements.txt — зависимости Python.
    Dockerfile — конфигурация контейнера.