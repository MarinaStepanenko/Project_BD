import json

import psycopg2

from config import DB_CONFIG


def load_data_from_json(json_file):
    """
    Загружает данные из json файла и размещает их в таблицу employers и vacancies.
    """
    conn = None
    cursor = None

    try:
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()

        employers_dict = {}
        vacancies_list = data.get("items", [])
        for vacancy in vacancies_list:
            employer = vacancy.get("employer", {})
            emp_id = employer.get("id")
            if emp_id and emp_id not in employers_dict:
                employers_dict[emp_id] = {
                    "employer_id": int(emp_id),
                    "company_name": employer.get("name"),
                    "url": employer.get("alternate_url"),
                }
        employers_list = list(employers_dict.values())

        for employer in employers_list:
            cursor.execute(
                """
                INSERT INTO employers (employer_id, company_name, url)
                VALUES (%s, %s, %s)
                ON CONFLICT (employer_id) DO NOTHING
            """,
                (employer["employer_id"], employer["company_name"], employer["url"]),
            )

        for vacancy in vacancies_list:
            salary = vacancy.get("salary") or {}
            location = vacancy.get("area") or {}
            cursor.execute(
                """
                INSERT INTO vacancies (vacancy_id, employer_id, vacancy_name, location, salary_from, salary_to,
                vacancy_url)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (vacancy_id) DO NOTHING
            """,
                (
                    int(vacancy["id"]),
                    int(vacancy["employer"]["id"]),
                    vacancy["name"],
                    location["name"],
                    salary["from"],
                    salary["to"],
                    vacancy["alternate_url"],
                ),
            )
        conn.commit()
        print("Данные загружены в базу данных")

    except Exception as e:
        print(f"Ошибка: {e}")
        conn.rollback()

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
