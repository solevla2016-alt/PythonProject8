import psycopg2

from config import config


def create_database():
    conn = psycopg2.connect(dbname="postgres", **config())
    conn.autocommit = True
    cur = conn.cursor()

    cur.execute("DROP DATABASE IF EXISTS hh_project")
    cur.execute("CREATE DATABASE hh_project")

    cur.close()
    conn.close()


def create_tables():
    conn = psycopg2.connect(dbname="hh_project", **config())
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
