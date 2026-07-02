import psycopg2

from config import DB_CONFIG


class DBManager:

    def __init__(self):
        self.conn = psycopg2.connect(**DB_CONFIG)

    def close(self):
        """
        Закрывает соединение с БД.
        """
        if self.conn:
            self.conn.close()

    def get_companies_and_vacancies_count(self):
        """
        Получает список всех компаний и количество вакансий у каждой компании.
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.company_name, COUNT(v.vacancy_id)
                FROM employers e
                LEFT JOIN vacancies v on e.employer_id = v.employer_id
                GROUP BY e.employer_id, e.company_name
                ORDER BY COUNT(v.vacancy_id) DESC  
            """)
            return cur.fetchall()

    def get_all_vacancies(self):
        """
        Получает список всех вакансий с указанием названия компании, названия вакансии и зарплаты и ссылки на вакансию.
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.company_name, v.vacancy_name, v.salary_from, v.salary_to, v.vacancy_url
                FROM vacancies v
                LEFT JOIN employers e on e.employer_id = v.employer_id
                ORDER BY v.vacancy_name
            """)
            return cur.fetchall()

    def get_avg_salary(self):
        """
        Получает среднюю зарплату по вакансиям.
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT AVG(
                (COALESCE(salary_from, salary_to) + COALESCE(salary_to, salary_from)) / 2.0
                ), COUNT(vacancy_id)
                FROM vacancies
                WHERE salary_from IS NOT NULL OR salary_to IS NOT NULL
                """)
            return cur.fetchone()
                

    def get_vacancies_with_higher_salary(self):
        """
        Получает
        список всех вакансий, у которых зарплата выше средней по всем вакансиям.
        """
        with self.conn.cursor() as cur:
            cur.execute("""
                WITH avg_salary AS (
                    SELECT AVG(
                    (COALESCE(salary_from, salary_to) + COALESCE(salary_to, salary_from)) / 2.0
                ) AS avg_val
                FROM vacancies
                WHERE salary_from IS NOT NULL OR salary_to IS NOT NULL
                )
                SELECT * FROM vacancies
                WHERE (COALESCE(salary_from, salary_to) + COALESCE(salary_to, salary_from)) / 2.0 > (SELECT avg_val FROM avg_salary)
                ORDER BY salary_from DESC
                """)
            return cur.fetchall()

    def get_vacancies_with_keyword(self, keyword):
        """Получает список всех вакансий, в названии которых содержатся переданные в метод слова, например python."""
        with self.conn.cursor() as cur:
            cur.execute("""
                 SELECT * FROM vacancies 
                 WHERE vacancy_name ILIKE %s
                """, (f'%{keyword}%',))
