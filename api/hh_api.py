import requests


def safe_get(url, params=None):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.HTTPError as e:
        print(f"Ошибка HTTP: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Ошибка запроса: {e}")

    return None


class HHApi:
    BASE_URL = "https://api.hh.ru/"

    def get_employer(self, employer_id: int):
        url = f"{self.BASE_URL}employers/{employer_id}"
        return safe_get(url)

    def get_vacancies(self, employer_id: int):
        url = f"{self.BASE_URL}vacancies"
        params = {"employer_id": employer_id, "per_page": 100}
        data = safe_get(url, params=params)
        return data.get("items", []) if data else []
