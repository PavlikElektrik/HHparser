import requests


class HHApi:
    BASE_URL = "https://api.hh.ru/vacancies"

    def __init__(self):
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
            " AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/116.0.5845.96 Safari/537.36"
        }

    def _connect(self):
        resp = requests.get("https://api.hh.ru/status",
                            headers=self.headers)
        if resp.status_code != 200:
            raise ConnectionError(f"hh.ru API недоступен, "
                                  f"status={resp.status_code}")

    def get_vacancies(self, text: str,
                      per_page: int = 50,
                      page: int = 0):
        if not text or not text.strip():
            raise ValueError("Поисковый запрос (text) не может быть пустым")

        params = {
            "text": text,
            "per_page": str(min(max(per_page, 1), 100)),  # ограничиваем
            "page": str(max(page, 0)),
        }

        resp = requests.get(self.BASE_URL, headers=self.headers, params=params)

        if resp.status_code != 200:
            raise ConnectionError(
                f"Ошибка API, status={resp.status_code}, message={resp.text}"
            )

        return resp.json().get("items", [])

    def get_all_pages(self, text, per_page=50, max_pages=1):
        all_items = []
        for page in range(max_pages):
            items = self.get_vacancies(text=text, per_page=per_page, page=page)
            if not items:
                break
            all_items.extend(items)
        return all_items
