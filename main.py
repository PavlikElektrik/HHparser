from src.hh_api import HHApi
from src.vacancy import Vacancy
from src.json_saver import JSONSaver
from src.utils import filter_vacancies_by_keywords, get_top_n, print_vacancies, sort_vacancies_by_salary

def user_interaction():
    hh_api = HHApi()
    saver = JSONSaver()  # по умолчанию vacancies.json

    print("=== Поиск вакансий на HeadHunter ===")
    search_query = input("Введите поисковый запрос (например, 'Python developer'): ").strip()
    try:
        n_pages = int(input("Сколько страниц (по 50 вакансий) загрузить? (рекомендуется 1-3): ") or "1")
    except ValueError:
        n_pages = 1

    # получим вакансии
    print("Запрашиваю вакансии у hh.ru...")
    raw_items = hh_api.get_all_pages(text=search_query, per_page=50, max_pages=n_pages)
    vacancies = Vacancy.cast_to_object_list(raw_items)
    print(f"Получено {len(vacancies)} вакансий.")

    # сохраняем все (без дублей)
    for v in vacancies:
        saver.add_vacancy(v)
    print("Вакансии сохранены в файл.")

    # Фильтрация по ключевым словам
    filter_words = input("Введите ключевые слова для фильтрации (через пробел), или Enter чтобы пропустить: ").split()
    filtered = filter_vacancies_by_keywords(vacancies, filter_words)

    # Вывод топ-N
    try:
        top_n = int(input("Сколько вакансий вывести в TOP N? (0 чтобы не выводить): ") or "0")
    except ValueError:
        top_n = 0

    if top_n > 0:
        top = get_top_n(filtered, top_n)
        print_vacancies(top)
    else:
        # иначе просто отсортировать и показать первые 10
        sorted_list = sort_vacancies_by_salary(filtered)
        print_vacancies(sorted_list[:10])


if __name__ == "__main__":
    user_interaction()
