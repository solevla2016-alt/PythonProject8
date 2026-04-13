from db.db_create import create_database, create_tables
from db.db_insert import fill_db
from db.db_manager import DBManager


def main():
    create_database()
    create_tables()
    fill_db()

    db = DBManager()

    print("\nКомпании и количество вакансий:")
    for row in db.get_companies_and_vacancies_count():
        print(row)

    print("\nСредняя зарплата:", db.get_avg_salary())


if __name__ == "__main__":
    main()