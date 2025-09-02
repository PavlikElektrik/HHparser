from typing import List
from .vacancy import Vacancy


def filter_vacancies_by_keywords(
        vacancies: List[Vacancy], keywords: List[str]
) -> List[Vacancy]:
    """
    Возвращает вакансии, где хотя бы одно ключевое слово
    встречается в заголовке или описании.
    """
    if not keywords:
        return vacancies[:]
    kws = [k.lower() for k in keywords]
    result = []
    for v in vacancies:
        text = (v.title + " " + v.description).lower()
        if any(k in text for k in kws):
            result.append(v)
    return result


def sort_vacancies_by_salary(
        vacancies: List[Vacancy], reverse: bool = True
) -> List[Vacancy]:
    """
    Сортирует вакансии по средней зарплате (по убыванию по умолчанию).
    """
    return sorted(vacancies, key=lambda v: v.avg_salary, reverse=reverse)


def get_top_n(vacancies: List[Vacancy], n: int) -> List[Vacancy]:
    return sort_vacancies_by_salary(vacancies)[: max(0, n)]


def print_vacancies(vacancies: List[Vacancy]) -> None:
    if not vacancies:
        print("Вакансий нет.")
        return
    for v in vacancies:
        print("-" * 40)
        print(f"{v.title} (id={v.id})")
        salary_str = (
            f"{int(v.salary_from):,}".replace(",", " ")
            if v.salary_from or v.salary_to
            else "Зарплата не указана"
        )
        if v.salary_from and v.salary_to:
            salary_str = (
                    f"{int(v.salary_from):,}".replace(",", " ")
                    + " - "
                    + f"{int(v.salary_to):,}".replace(",", " ")
            )
        if v.currency:
            salary_str = salary_str + f" {v.currency}"
        print(f"Зарплата: {salary_str}")
        print(f"Ссылка: {v.url}")
        print(
            f"Описание: {v.description[:200] +
                         ('...' if len(v.description) > 200 else '')}"
        )
    print("-" * 40)
