import psycopg2

from config import config


def create_database():
    """Создание базы данных"""

    params = config()

    conn = psycopg2.connect(
        dbname="postgres",  # подключаемся к системной БД
        user=params["user"],
        password=params["password"],
        host=params["host"],
        port=params["port"],
    )

    conn.autocommit = True
    cur = conn.cursor()

    cur.execute("DROP DATABASE IF EXISTS hh_project")
    cur.execute("CREATE DATABASE hh_project")

    cur.close()
    conn.close()


def create_tables():
    """Создание таблиц"""

    params = config()

    conn = psycopg2.connect(**params)  # тут уже hh_project из ini
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE employers (
            employer_id SERIAL PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)

    cur.execute("""
        CREATE TABLE vacancies (
            vacancy_id SERIAL PRIMARY KEY,
            employer_id INT REFERENCES employers(employer_id),
            title TEXT,
            salary_from INT,
            salary_to INT,
            url TEXT
        )
    """)

    conn.commit()
    cur.close()
    conn.close()
