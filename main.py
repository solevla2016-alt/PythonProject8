from db.db_create import create_database, create_tables
from db.db_insert import fill_db
from db.db_manager import DBManager


def main():
    create_database()
    create_tables()
    fill_db()

    db = DBManager()

    # Компании и количество вакансий
    print("\nКомпании и количество вакансий:\n")
    for name, count in db.get_companies_and_vacancies_count():
        print(f"{name}: {count} вакансий")

    # Все вакансии
    print("\nВсе вакансии:\n")
    for company, title, salary_from, salary_to, url in db.get_all_vacancies():
        print(
            f"Компания: {company}\n"
            f"Вакансия: {title}\n"
            f"Зарплата: {salary_from} - {salary_to}\n"
            f"Ссылка: {url}\n"
            f"{'-' * 40}"
        )

    # Средняя зарплата
    avg_salary = db.get_avg_salary()
    print(f"\nСредняя зарплата: {avg_salary:.2f}")

    # Вакансии выше средней
    print("\nВакансии с зарплатой выше средней:\n")
    for title, salary_from, salary_to in db.get_vacancies_with_higher_salary():
        print(f"{title}: {salary_from} - {salary_to}")

    # Поиск по ключевому слову
    keyword = "python"
    print(f"\nВакансии по ключевому слову: {keyword}\n")
    for title, url in db.get_vacancies_with_keyword(keyword):
        print(f"{title}\n{url}\n")


if __name__ == "__main__":
    main()
