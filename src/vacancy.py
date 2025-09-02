from typing import Optional, Dict, Any, List
import re


class Vacancy:
    __slots__ = (
        "id",
        "title",
        "url",
        "salary_from",
        "salary_to",
        "currency",
        "description",
    )

    def __init__(
        self,
        id: str,
        title: str,
        url: str,
        salary_from: Optional[float] = None,
        salary_to: Optional[float] = None,
        currency: Optional[str] = None,
        description: Optional[str] = None,
    ):
        self.id = id
        self.title = title or "Без названия"
        self.url = url or ""
        self.salary_from = self._validate_salary(salary_from)
        self.salary_to = self._validate_salary(salary_to)
        self.currency = currency or ""
        self.description = description or ""

    def _validate_salary(self, value: Optional[float]) -> float:
        if value is None:
            return 0.0
        try:
            return float(value)
        except (TypeError, ValueError):
            if isinstance(value, str):
                digits = re.sub(r"[^\d.]", "", value)
                if digits:
                    try:
                        return float(digits)
                    except ValueError:
                        return 0.0
            return 0.0

    @property
    def avg_salary(self) -> float:
        if self.salary_from and self.salary_to:
            return (self.salary_from + self.salary_to) / 2.0
        return self.salary_from or self.salary_to or 0.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "url": self.url,
            "salary_from": self.salary_from,
            "salary_to": self.salary_to,
            "currency": self.currency,
            "description": self.description,
        }

    @classmethod
    def from_hh_item(cls, item: Dict[str, Any]) -> "Vacancy":
        vid = str(item.get("id", ""))
        title = item.get("name") or item.get("title") or ""
        url = item.get("alternate_url") or item.get("url") or ""

        salary_block = item.get("salary")
        salary_from = None
        salary_to = None
        currency = None
        if isinstance(salary_block, dict) and salary_block:
            salary_from = salary_block.get("from")
            salary_to = salary_block.get("to")
            currency = salary_block.get("currency")

        snippet = item.get("snippet") or {}
        desc_parts = []
        if isinstance(snippet, dict):
            if snippet.get("requirement"):
                desc_parts.append(snippet.get("requirement"))
            if snippet.get("responsibility"):
                desc_parts.append(snippet.get("responsibility"))
        if not desc_parts:
            employer = item.get("employer") or {}
            emp_name = employer.get("name") \
                if isinstance(employer, dict) else None
            area = item.get("area") or {}
            area_name = area.get("name") if isinstance(area, dict) else None
            if emp_name:
                desc_parts.append(f"Работодатель: {emp_name}")
            if area_name:
                desc_parts.append(f"Регион: {area_name}")

        description = " | ".join([p for p in desc_parts if p])

        return cls(
            id=vid,
            title=title,
            url=url,
            salary_from=salary_from,
            salary_to=salary_to,
            currency=currency,
            description=description,
        )

    @classmethod
    def cast_to_object_list(cls,
                            items: List[Dict[str, Any]]) -> List["Vacancy"]:
        return [cls.from_hh_item(it) for it in items]

    def __lt__(self, other: "Vacancy") -> bool:
        return self.avg_salary < other.avg_salary

    def __le__(self, other: "Vacancy") -> bool:
        return self.avg_salary <= other.avg_salary

    def __gt__(self, other: "Vacancy") -> bool:
        return self.avg_salary > other.avg_salary

    def __ge__(self, other: "Vacancy") -> bool:
        return self.avg_salary >= other.avg_salary

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Vacancy):
            return NotImplemented
        return self.id == other.id
