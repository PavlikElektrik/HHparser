from src.vacancy import Vacancy


def test_salary_validation_and_avg():
    v1 = Vacancy(
        id="1", title="A", url="",
        salary_from=100000,
        salary_to=140000, currency="RUR"
    )
    assert v1.salary_from == 100000.0
    assert v1.salary_to == 140000.0
    assert v1.avg_salary == 120000.0

    v2 = Vacancy(id="2", title="B", url="", salary_from=None, salary_to=None)
    assert v2.avg_salary == 0.0


def test_salary_parsing_and_none():
    v = Vacancy(id="1", title="T", url="u",
                salary_from="100 000",
                salary_to="150000")
    assert int(v.salary_from) == 100000
    assert int(v.salary_to) == 150000
    v2 = Vacancy(id="2", title="T2", url="u2",
                 salary_from=None, salary_to=None)
    assert v2.avg_salary == 0.0


def test_comparisons_and_equality():
    a = Vacancy(id="a", title="A", url="", salary_from=200)
    b = Vacancy(id="b", title="B", url="", salary_from=100)
    assert a > b
    assert b < a
    c = Vacancy(id="a", title="A", url="", salary_from=200)
    assert a == c


def test_from_hh_item_and_cast():
    item = {
        "id": "x",
        "name": "Name",
        "alternate_url": "http://x",
        "salary": None,
        "snippet": {"requirement": "req", "responsibility": "res"},
    }
    v = Vacancy.from_hh_item(item)
    assert "req" in v.description
    item2 = {
        "id": "y",
        "name": "N2",
        "alternate_url": "http://y",
        "salary": None,
        "snippet": {},
        "employer": {"name": "EMP"},
        "area": {"name": "Moscow"},
    }
    v2 = Vacancy.from_hh_item(item2)
    assert "Работодатель" in v2.description and "Регион" in v2.description

    # cast_to_object_list
    lst = Vacancy.cast_to_object_list([item])
    assert isinstance(lst[0], Vacancy)
