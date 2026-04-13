import requests

class HHApi:
    BASE_URL = "https://api.hh.ru/"

    def get_employer(self, employer_id: int) -> dict:
        return requests.get(f"{self.BASE_URL}employers/{employer_id}").json()

    def get_vacancies(self, employer_id: int) -> list:
        params = {"employer_id": employer_id, "per_page": 100}
        return requests.get(f"{self.BASE_URL}vacancies", params=params).json()["items"]