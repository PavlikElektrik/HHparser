from abc import ABC, abstractmethod
from typing import List
from .vacancy import Vacancy


class BaseStorage(ABC):
    """
    Абстрактный класс для работы с хранилищем вакансий.
    """

    @abstractmethod
    def add_vacancy(self, vacancy: Vacancy) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_all(self) -> List[Vacancy]:
        raise NotImplementedError

    @abstractmethod
    def delete_vacancy(self, vacancy: Vacancy) -> None:
        raise NotImplementedError
