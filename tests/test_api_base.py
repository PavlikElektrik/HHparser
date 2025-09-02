from src.api_base import BaseAPI


class DummyAPI(BaseAPI):
    def __init__(self, base_url):
        super().__init__(base_url)
        self.connected = False

    def _connect(self):
        self.connected = True

    def get_vacancies(self, text, per_page=20, page=0):
        # вызываем проверку подключения внутри
        self._connect()
        if not self.connected:
            raise RuntimeError("not connected")
        return [{"id": "1", "name": "A"}]


def test_dummy_base_api():
    api = DummyAPI("http://example.com")
    assert api.base_url == "http://example.com"
    items = api.get_vacancies("python")
    assert isinstance(items, list)
    assert items[0]["id"] == "1"
