# Проект: Парсер вакансий HH.ru

> Курсова́я работа: интеграция с внешним API (hh.ru), сохранение вакансий и удобная работа с ними (добавление, фильтрация, удаление), плюс тесты.

---

## 📚 Содержание

- [Описание](#-описание)
- [Функциональность](#-функциональность)
- [Структура проекта](#-структура-проекта)
- [Установка](#-установка)
- [Быстрый старт](#-быстрый-старт)
- [Использование](#-использование)
  - [Импорт локального файла `vacancies.json`](#импорт-локального-файла-vacanciesjson)
  - [Работа с API hh.ru](#работа-с-api-hhru)
  - [Параметры CLI](#параметры-cli)
- [Тестирование](#-тестирование)
- [Требования и зависимости](#-требования-и-зависимости)


---

## 🧾 Описание

Проект на Python, который:

- получает вакансии с **HH.ru** через официальный API,
- преобразует ответы API в объектную модель `Vacancy`,
- сохраняет данные в JSON-файл через `JSONSaver` без дублей,
- позволяет импортировать локальный файл `data/vacancies.json` (например, предоставленный преподавателем),
- сортирует вакансии по зарплате и выводит **топ N**.

Проект реализован в ООП-стиле с абстракциями для API и файлового хранилища, типизирован и покрыт тестами `pytest`.

---

## ✅ Функциональность

- Абстрактный класс для работы с API и реализация для **hh.ru**.
- Класс `Vacancy` с валидацией, `__slots__`, методами сравнения по зарплате.
- Абстрактный класс коннектора для файлов + реализация `JSONSaver` (JSON-хранилище, без дублей).
- Консольная утилита для импорта локального `vacancies.json` и вывода **ТОП N** вакансий.
- Тесты: преобразование данных, импорт, сохранение.

---

## 📂 Структура проекта

```text
project/
│
├── data/
│   ├── vacancies.json             # Исходные данные (можно положить свои)
│   └── collected_vacancies.json   # Хранилище вакансий (создаётся в процессе)
│
├── src/
│   ├── vacancy.py                 # Класс Vacancy (валидация, сравнение, to_dict)
│   ├── json_saver.py              # JSONSaver (добавление, чтение, без дублей)
│   ├── hh_api.py                  # Работа с API hh.ru (HeadHunterAPI/HHApi)
│   ├── data_import.py             # CLI: импорт локальных данных и вывод ТОП N
│   └── __init__.py
│
├── tests/
│   ├── test_data_import.py        # Интеграционный тест импорта
│   ├── test_vacancy.py            # Тесты для модели Vacancy
│   ├── test_json_saver.py         # Тесты для JSONSaver
│   └── __init__.py
│
├── requirements.txt
└── README.md
```
---
## 🛠 Установка
```bash
git clone <url-репозитория>
cd HHparser
poetry install 
```
---
## ⚡ Быстрый старт
#### 1. Положите ваш файл с вакансиями в data/vacancies.json.
#### 2.Запустите импорт и выведите топ-5:
```bash
python -m src.data_import --input data/vacancies.json --output data/collected_vacancies.json --top 5
```
#### Пример фргамента вывода
```text
Найдено записей в файле: 20
Добавлено новых вакансий: 20
ТОП 5 вакансий по средней зарплате:
1. Python Developer (id=123) — avg_salary=150000 RUR
2. ...
```
---
## 🧰 Использование
#### Импорт локального файла vacancies.json
```bash
python -m src.data_import \
  --input data/vacancies.json \
  --output data/collected_vacancies.json \
  --top 10
```
#### Работа с API hh.ru
```bash
from src.hh_api import HHApi
from src.vacancy import Vacancy

hh = HHApi()
items = hh.get_vacancies("Python разработчик")  # возвращает список словарей из API
vacancies = Vacancy.cast_to_object_list(items)  # превращаем в объекты Vacancy
```

Далее можно сохранять через JSONSaver:
```bash
from src.json_saver import JSONSaver

saver = JSONSaver("data/collected_vacancies.json")
for v in vacancies:
    saver.add_vacancy(v)  # дубли не добавляются
```
---
## Параметры CLI
| Параметр   | Коротко | По умолчанию                    | Описание                                             |
|------------|---------|---------------------------------|------------------------------------------------------|
| `--input`  | `-i`    | `data/vacancies.json`           | Путь к входному файлу HH-формата (`{"items":[...]}`) |
| `--output` | `-o`    | `data/collected_vacancies.json` | Путь к JSON-хранилищу вакансий                       |
| `--top`    | `-t`    | `5`                             | Сколько топ-вакансий показать в консоли              |

---


## 🧪 Тестирование
```bash
pytest -v
```
Пример проверок:

test_data_import.py — чтение локального JSON, конвертация в Vacancy, запись через JSONSaver, консольный вывод.

test_vacancy.py — валидация полей, вычисление средней зарплаты, сравнения (<, >, ==).

test_json_saver.py — добавление без дублей, чтение/запись списка словарей.

Чтобы измерить покрытие (опционально, если установлен pytest-cov):

```bash
pytest --cov=src --cov-report=term-missing
```
---
## 📦 Требования и зависимости
```text
Python 3.9+

Poetry

Основные пакеты:

requests — работа с HTTP (API hh.ru)

pytest — тесты

flake8,mypy
```



