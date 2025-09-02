from src.storage_base import BaseStorage
from src.vacancy import Vacancy


class InMemoryStorage(BaseStorage):
    def __init__(self):
        self._store = []

    def add_vacancy(self, vacancy: Vacancy) -> None:
        self._store.append(vacancy)

    def get_all(self):
        return list(self._store)

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        self._store = [v for v in self._store if v.id != vacancy.id]


def test_inmemory_storage_basic():
    s = InMemoryStorage()
    v = Vacancy(id="1", title="T", url="u", salary_from=10)
    s.add_vacancy(v)
    assert s.get_all()[0].id == "1"
    s.delete_vacancy(v)
    assert s.get_all() == []
