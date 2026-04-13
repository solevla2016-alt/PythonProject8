HH.ru Vacancies Database Project

Описание проекта

Проект предназначен для получения данных о работодателях и их вакансиях с сайта hh.ru с использованием публичного API.  
Полученные данные сохраняются в базу данных PostgreSQL и доступны для анализа через SQL-запросы.

Функциональность

Проект реализует:

- Получение данных о работодателях через API hh.ru
- Получение вакансий выбранных компаний
- Создание базы данных PostgreSQL
- Создание таблиц:
  - employers (работодатели)
  - vacancies (вакансии)
- Заполнение таблиц данными
- Работа с данными через класс `DBManager`

---
Структура базы данных

Таблица `employers`
- `employer_id` — первичный ключ
- `name` — название компании

Таблица `vacancies`
- `vacancy_id` — первичный ключ
- `employer_id` — внешний ключ (связь с employers)
- `title` — название вакансии
- `salary_from` — зарплата от
- `salary_to` — зарплата до
- `url` — ссылка на вакансию

Используемые технологии

- Python
- PostgreSQL
- psycopg2
- requests

Установка и запуск

1. Клонировать репозиторий
git clone <ссылка_на_репозиторий>
cd project

2. Установить зависимости
pip install -r requirements.txt

3. Настроить подключение к БД
В файле config.py указать параметры:

def config():
    return {
        "user": "postgres",
        "password": "your_password",
        "host": "localhost",
        "port": 5432
    }

4. Запустить проект
python main.py

Рализованные методы (DBManager):

get_companies_and_vacancies_count()
Получает список компаний и количество вакансий у каждой

get_all_vacancies()
Получает все вакансии с указанием компании, зарплаты и ссылки

get_avg_salary()
Вычисляет среднюю зарплату по вакансиям

get_vacancies_with_higher_salary()
Возвращает вакансии с зарплатой выше средней

get_vacancies_with_keyword(keyword)
Поиск вакансий по ключевому слову

Примеры SQL-проверки
SELECT * FROM employers;
SELECT * FROM vacancies;
SELECT COUNT(*) FROM employers;
SELECT COUNT(*) FROM vacancies;

Проверка связей
SELECT e.name, v.title
FROM vacancies v
JOIN employers e ON v.employer_id = e.employer_id;

Структура проекта

project/
│
├── main.py
├── config.py
│
├── api/
│   └── hh_api.py
│
├── db/
│   ├── db_create.py
│   ├── db_insert.py
│   └── db_manager.py
│
├── requirements.txt
├── .gitignore
└── README.md