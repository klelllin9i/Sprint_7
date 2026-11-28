# Sprint_7: тесты API сервиса Яндекс Самокат

## Запуск

    pip install -r requirements.txt
    pytest --alluredir=allure_results --clean-alluredir

## Отчёт Allure

Нужны Java и Allure CLI.

    allure generate allure_results -o allure_report --clean
    allure open allure_report

В репозиторий попадает `allure_report`, папка `allure_results` исключена в `.gitignore`.

## Структура

- `tests/` — по классу на каждую ручку
- `conftest.py` — подготовка и удаление тестовых данных
- `helpers.py` — генерация данных и запросы курьера
- `data.py` — тестовые данные и ожидаемые ответы
- `urls.py` — адреса ручек
