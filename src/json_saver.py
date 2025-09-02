import json
from typing import List
from pathlib import Path
from .storage_base import BaseStorage
from .vacancy import Vacancy


class JSONSaver(BaseStorage):
    """
    Хранилище вакансий в JSON-файле.
    Сохраняет список словарей, соответствующих Vacancy.to_dict().
    Не добавляет дубли (по id).
    """

    def __init__(self, filename: str = "vacancies.json"):
        self._filename = Path(filename)
        # ensure file exists
        if not self._filename.exists():
            self._filename.write_text("[]", encoding="utf-8")

    def _load_raw(self) -> List[dict]:
        try:
            data = json.loads(self._filename.read_text(encoding="utf-8"))
            if isinstance(data, list):
                return data
            return []
        except (json.JSONDecodeError, FileNotFoundError):
            return []

    def _save_raw(self, raw: List[dict]) -> None:
        self._filename.write_text(
            json.dumps(raw, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    def add_vacancy(self, vacancy: Vacancy) -> None:
        raw = self._load_raw()
        existing_ids = {item.get("id") for item in raw}
        if vacancy.id in existing_ids:
            # не добавляем дубликат
            return
        raw.append(vacancy.to_dict())
        self._save_raw(raw)

    def get_all(self) -> List[Vacancy]:
        raw = self._load_raw()
        return [Vacancy(**item) for item in raw]

    def delete_vacancy(self, vacancy: Vacancy) -> None:
        raw = self._load_raw()
        new_raw = [item for item in raw if item.get("id") != vacancy.id]
        self._save_raw(new_raw)
