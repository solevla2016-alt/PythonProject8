import psycopg2

from api.hh_api import HHApi
from config import config

EMPLOYERS = [1740, 3529, 78638, 15478, 2180, 80, 2748, 1057, 3776, 174]


def fill_db():
    api = HHApi()
    conn = psycopg2.connect(dbname="hh_project", **config())

    for emp_id in EMPLOYERS:
        employer = api.get_employer(emp_id)
        with conn.cursor() as cur:
            cur.execute(
                "INSERT INTO employers (name) VALUES (%s) RETURNING employer_id",
                (employer["name"],),
            )
            db_emp_id = cur.fetchone()[0]

        vacancies = api.get_vacancies(emp_id)

        for vac in vacancies:
            salary = vac.get("salary")
            salary_from = salary["from"] if salary else None
            salary_to = salary["to"] if salary else None

            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO vacancies (employer_id, title, salary_from, salary_to, url)
                    VALUES (%s, %s, %s, %s, %s)
                """,
                    (
                        db_emp_id,
                        vac["name"],
                        salary_from,
                        salary_to,
                        vac["alternate_url"],
                    ),
                )

    conn.commit()
    conn.close()
