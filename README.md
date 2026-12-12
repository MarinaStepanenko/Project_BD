# Project_BD

Консольное приложение на Python: получает данные о работодателях и вакансиях через API hh.ru, загружает их в PostgreSQL и строит отчёты SQL-запросами.

## Стек

- Python 3.14
- requests (API hh.ru), psycopg2 (PostgreSQL)
- PostgreSQL, python-dotenv
- Poetry

## Что умеет

- Интерактивное меню: создать таблицы, загрузить данные из JSON, найти компании по ключевому слову, получить вакансии по ID компаний
- `src/hh_api.py` — запросы к API hh.ru (работодатели и вакансии) с паузой между запросами
- `src/create_tables.py` — схема БД: таблицы `employers` и `vacancies`
- `src/load_data.py` — загрузка вакансий из JSON в PostgreSQL без дублей
- `src/db_manager.py` — отчёты:
  - компании и количество вакансий у каждой
  - все вакансии с зарплатами и ссылками
  - средняя зарплата по вакансиям
  - вакансии с зарплатой выше средней
  - поиск вакансий по ключевому слову
- В папке `data/` — примеры ответов API hh.ru

## Структура

```
main.py            — CLI-меню
config.py          — параметры подключения к PostgreSQL
src/hh_api.py      — работа с API hh.ru
src/create_tables.py — создание таблиц
src/load_data.py   — загрузка данных в БД
src/db_manager.py  — SQL-отчёты
data/              — примеры JSON-ответов hh.ru
```

## Запуск

1. Создайте базу данных `Project_DB` в PostgreSQL.
2. Укажите параметры подключения в `config.py` (`DB_CONFIG`).
3. Установите зависимости и запустите:

```bash
poetry install
cd src
set PYTHONPATH=.          # Windows
# export PYTHONPATH=.     # macOS / Linux
python ../main.py
```
