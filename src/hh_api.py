import json
import time

import requests


def get_companies():
    """
    Извлекает уникальные компании из файла с вакансиями и сохраняет их в отдельный JSON.

    Функция читает файл ../data/hh_data.json, который содержит список вакансий в ключе "items".
    Из каждой вакансии извлекается информация о работодателе (employer).
    Компании группируются по уникальному ID, чтобы избежать дублирования.
    """

    with open("../data/hh_data.json", "r", encoding="UTF-8") as f:
        data = json.load(f)

    employers = {}
    for company in data["items"]:
        employer = company.get("employer")
        emp_id = employer.get("id")

        if emp_id and emp_id not in employers:
            employers[emp_id] = {
                "company_id": int(emp_id),
                "name": employer.get("name"),
                "url": employer.get("alternate_url"),
            }
    employers_list = list(employers.values())

    with open("../data/employers_data.json", "w", encoding="utf-8") as f:
        json.dump(employers_list, f, ensure_ascii=False, indent=2)

    return employers_list


get_companies()


def get_id_from_json(file="../data/employers_data.json"):
    """
    Извлекает список ID компаний из JSON-файла.
    """
    id_list = []
    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)
        for d in data:
            if d["company_id"] and d["company_id"] not in id_list:
                id_list.append(d["company_id"])
    return id_list


ids_from_json = get_id_from_json()

additional_companies = [
    {"company_id": 3776, "name": "МТС"},
    {"company_id": 2381, "name": "Avito"},
    {"company_id": 80, "name": "Альфа-Банк"},
    {"company_id": 2180, "name": "Ozon"},
    {"company_id": 1455, "name": "HeadHunter"},
]

for company in additional_companies:
    ids_from_json.append(company["company_id"])


def get_employer_by_keyword(keyword, per_page=10):
    """
    Получить информацию о компаниях и id с сайта, если мы его не знаем.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }  # "MyApp/1.0 (m4liwka007@yandex.ru)"}
    params = {"text": keyword, "only_with_vacancies": "true", "per_page": per_page}
    response = requests.get(
        url="https://api.hh.ru/employers", headers=headers, params=params, timeout=10
    )
    companies = response.json().get("items", [])
    return [{"company_id": int(c["id"]), "name": c["name"]} for c in companies]


def get_vacancies_by_id(company_ids=None, per_page=50, text=None):
    """
    Получить информацию о вакансиях с сайта, если нет ошибки 403.
    Если есть, работаем с готовым Json.
    """
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }  # "MyApp/1.0 (m4liwka007@yandex.ru)"}
    if company_ids is None:
        company_ids = [3776, 2381, 80, 2180, 1455, 1001, 1002, 1003, 1004, 1005]

    all_vacancies = []

    for company_id in company_ids:
        query_parameters = {
            "per_page": per_page,
            "employer_id": company_id,
        }
        if text:
            query_parameters["text"] = text

        response = requests.get(
            url="https://api.hh.ru/vacancies",
            headers=headers,
            params=query_parameters,
            timeout=10,
        )
        if response.status_code == 200:
            vacancies = response.json().get("items", [])
            all_vacancies.extend(vacancies)
        else:
            print(f"ID {company_id}: ошибка {response.status_code}")

        time.sleep(1)

    return all_vacancies
