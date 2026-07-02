import psycopg2

from config import DB_CONFIG


def create_tables():
    """
    Создает таблицы в базе данных для компаний и вакансий.
    """
    try:

        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employers (
                employer_id INT PRIMARY KEY,
                company_name VARCHAR(200) NOT NULL, 
                description TEXT,
                url VARCHAR(255)
                )
            """)
        print("Таблица 'employers' создана")

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS vacancies (
                vacancy_id INT PRIMARY KEY,
                employer_id INT REFERENCES employers(employer_id),
                vacancy_name VARCHAR(150),
                location VARCHAR(150),
                salary_from INT,
                salary_to INT,
                vacancy_url VARCHAR(255)
                )
            """)
        print("Таблица 'vacancies' создана")
        conn.commit()

    except psycopg2.Error as e:
        print(f"Ошибка PostreSQL: {e}")
        if conn:
            conn.rollback()
    except Exception as e:
        print(f"Ошибка: {e}")
        if conn:
            conn.rollback()
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
