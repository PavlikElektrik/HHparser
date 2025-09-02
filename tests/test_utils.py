from src.utils import (
    filter_vacancies_by_keywords,
    sort_vacancies_by_salary,
    get_top_n,
    print_vacancies,
)
from src.vacancy import Vacancy


def test_filter_sort_top_and_print(capsys):
    v1 = Vacancy(
        id="1",
        title="Python dev",
        url="",
        salary_from=1000,
        salary_to=2000,
        currency="RUR",
        description="backend",
    )
    v2 = Vacancy(
        id="2",
        title="Java dev",
        url="",
        salary_from=500,
        salary_to=600,
        description="java",
    )
    # filter
    filtered = filter_vacancies_by_keywords([v1, v2], ["python"])
    assert len(filtered) == 1 and filtered[0].id == "1"
    # sort
    sorted_list = sort_vacancies_by_salary([v1, v2])
    assert sorted_list[0].id == "1"
    # top
    top = get_top_n([v1, v2], 1)
    assert len(top) == 1 and top[0].id == "1"
    # print
    print_vacancies([v1])
    out = capsys.readouterr().out
    assert "Python dev" in out and "Зарплата" in out
