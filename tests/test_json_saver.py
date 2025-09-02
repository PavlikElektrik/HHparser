import json
from src.json_saver import JSONSaver
from src.vacancy import Vacancy


def test_add_and_delete(tmp_path):
    fname = tmp_path / "test_vac.json"
    saver = JSONSaver(str(fname))
    v = Vacancy(id="xx", title="T", url="http://x", salary_from=100)
    saver.add_vacancy(v)
    all_v = saver.get_all()
    assert any(item.id == "xx" for item in all_v)

    saver.delete_vacancy(v)
    all_v = saver.get_all()
    assert not any(item.id == "xx" for item in all_v)


def test_add_no_duplicates(tmp_path):
    out = tmp_path / "out.json"
    saver = JSONSaver(str(out))
    v = Vacancy(id="id1", title="T", url="http://x", salary_from=100)
    saver.add_vacancy(v)
    saver.add_vacancy(v)  # попытка добавить дубли
    raw = json.loads(out.read_text(encoding="utf-8"))
    assert isinstance(raw, list)
    assert len(raw) == 1


def test_get_all_returns_vacancy_objects(tmp_path):
    out = tmp_path / "out2.json"
    saver = JSONSaver(str(out))
    v = Vacancy(id="id2", title="T2", url="http://y", salary_from=50)
    saver.add_vacancy(v)
    all_items = saver.get_all()
    assert len(all_items) == 1
    assert all(isinstance(x, Vacancy) for x in all_items)
