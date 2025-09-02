from abc import ABC, abstractmethod
from typing import List, Dict, Any
import requests


class BaseAPI(ABC):
    """
    Абстрактный класс для работы с API платформ вакансий.
    """

    base_url: str

    def __init__(self, base_url: str):
        self.base_url = base_url

    @abstractmethod
    def _connect(self) -> None:
        """
        Метод подключения к API — делает проверочный запрос к базовому URL.
        Должен бросать исключение при ошибке подключения.
        """
        raise NotImplementedError

    @abstractmethod
    def get_vacancies(self, text: str, per_page: int = 20, page: int = 0) -> List[Dict[str, Any]]:
        """
        Получить вакансии по текстовому запросу (ключевое слово).
        Возвращает список словарей (сырые записи из API).
        """
        raise NotImplementedError
