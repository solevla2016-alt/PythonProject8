import psycopg2

from config import config


class DBManager:

    def __init__(self):
        params = config()
        self.conn = psycopg2.connect(**params)

    def get_companies_and_vacancies_count(self):
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, COUNT(v.vacancy_id)
                FROM employers e
                LEFT JOIN vacancies v ON e.employer_id = v.employer_id
                GROUP BY e.name
            """)
            return cur.fetchall()

    def get_all_vacancies(self):
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT e.name, v.title, v.salary_from, v.salary_to, v.url
                FROM vacancies v
                JOIN employers e ON v.employer_id = e.employer_id
            """)
            return cur.fetchall()

    def get_avg_salary(self):
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT AVG((salary_from + salary_to)/2)
                FROM vacancies
            """)
            return cur.fetchone()[0]

    def get_vacancies_with_higher_salary(self):
        with self.conn.cursor() as cur:
            cur.execute("""
                SELECT title, salary_from, salary_to
                FROM vacancies
                WHERE (salary_from + salary_to)/2 > (
                    SELECT AVG((salary_from + salary_to)/2) FROM vacancies
                )
            """)
            return cur.fetchall()

    def get_vacancies_with_keyword(self, keyword):
        with self.conn.cursor() as cur:
            cur.execute(
                """
                SELECT title, url
                FROM vacancies
                WHERE LOWER(title) LIKE %s
            """,
                (f"%{keyword.lower()}%",),
            )
            return cur.fetchall()
