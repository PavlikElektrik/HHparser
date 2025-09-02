import json
import tempfile
from pathlib import Path

import pytest

from src.vacancy import Vacancy
from src.data_import import load_items_from_file, main


@pytest.fixture
def sample_json_file():
    """Создаём временный файл с тестовыми вакансиями."""
    items = {
        "items": [
            {
                "id": "1",
                "name": "Python Developer",
                "alternate_url": "http://example.com/1",
                "salary": {"from": 100000, "to": 150000, "currency": "RUR"},
                "snippet": {"requirement": "Python",
                            "responsibility": "Backend dev"},
            },
            {
                "id": "2",
                "name": "Data Analyst",
                "alternate_url": "http://example.com/2",
                "salary": {"from": 70000, "to": None, "currency": "RUR"},
                "snippet": {"requirement": "SQL"},
            },
        ]
    }
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
    Path(tmp.name).write_text(json.dumps(items), encoding="utf-8")
    yield Path(tmp.name)
    tmp.close()
    Path(tmp.name).unlink(missing_ok=True)


def test_load_items_from_file(sample_json_file):
    items = load_items_from_file(sample_json_file)
    assert isinstance(items, list)
    assert len(items) == 2
    assert items[0]["name"] == "Python Developer"


def test_vacancy_from_item(sample_json_file):
    items = load_items_from_file(sample_json_file)
    vacs = Vacancy.cast_to_object_list(items)
    assert len(vacs) == 2
    assert vacs[0].title == "Python Developer"
    assert vacs[0].avg_salary == 125000
    assert vacs[1].title == "Data Analyst"
    assert vacs[1].avg_salary == 70000


def test_main_integration(sample_json_file, capsys):
    # создаём временный выходной файл
    out_file = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
    out_path = Path(out_file.name)
    out_file.close()

    # эмулируем запуск main() с аргументами
    import sys

    sys.argv = [
        "prog",
        "--input",
        str(sample_json_file),
        "--output",
        str(out_path),
        "--top",
        "1",
    ]

    main()

    # проверяем вывод
    captured = capsys.readouterr()
    assert "Добавлено новых вакансий" in captured.out
    assert out_path.exists()
    saved_data = json.loads(out_path.read_text(encoding="utf-8"))
    assert isinstance(saved_data, list)
    assert len(saved_data) == 2
