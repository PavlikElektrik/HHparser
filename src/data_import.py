"""
Импорт локального data/vacancies.json в наше JSON-хранилище.

Запуск (из корня проекта):
    python -m src.data_import

"""

import argparse
import json
from pathlib import Path
from src.vacancy import Vacancy
from src.json_saver import JSONSaver


def load_items_from_file(path: Path):
    txt = path.read_text(encoding="utf-8")
    data = json.loads(txt)
    return data.get("items", [])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input",
        "-i",
        default="data/vacancies.json",
        help="файл с исходными вакансиями (HH формат)",
    )
    parser.add_argument(
        "--output",
        "-o",
        default="data/collected_vacancies.json",
        help="куда сохраняем вакансии",
    )
    parser.add_argument(
        "--top", "-t",
        type=int,
        default=5,
        help="сколько топ-вакансий показать"
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"Файл не найден: {input_path}")
        return

    items = load_items_from_file(input_path)
    print(f"Найдено записей в файле: {len(items)}")

    vacancies = Vacancy.cast_to_object_list(items)

    saver = JSONSaver(args.output)
    added = 0
    for v in vacancies:
        before = len(saver.get_all())
        saver.add_vacancy(v)
        after = len(saver.get_all())
        if after > before:
            added += 1

    print(f"Добавлено новых вакансий: {added}")

    sorted_v = sorted(vacancies,
                      key=lambda vv: vv.avg_salary,
                      reverse=True)
    print(f"ТОП {args.top} вакансий по средней зарплате:")
    for i, v in enumerate(sorted_v[: args.top], start=1):
        print(
            f"{i}. {v.title} (id={v.id}) — avg_salary={v.avg_salary}"
            f" {v.currency or ''}"
        )


if __name__ == "__main__":
    main()
