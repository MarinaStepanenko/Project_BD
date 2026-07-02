from db_manager import DBManager
from create_tables import create_tables
from load_data import load_data_from_json
from hh_api import get_vacancies_by_id, get_employer_by_keyword, get_companies, get_id_from_json

import json

def show_menu():
    """Отображает главное меню."""
    print("\n" + "=" * 60)
    print("🔍 УПРАВЛЕНИЕ ПРОЕКТОМ HH.RU PARSER")
    print("=" * 60)
    print("\nВыберите действие:")
    print("  1. Создать таблицы в базе данных")
    print("  2. Загрузить данные из JSON-файла")
    print("  3. Получить данные о компаниях по ключевому слову")
    print("  4. Получить вакансии по ID компаний")
    print("  5. Показать все компании и количество вакансий")
    print("  6. Показать все вакансии")
    print("  7. Показать среднюю зарплату")
    print("  8. Показать вакансии с зарплатой выше средней")
    print("  9. Найти вакансии по ключевому слову")
    print("  10. Выполнить все шаги (полный цикл)")
    print("  0. Выход")
    print("-" * 60)


def main():
    """Основная функция с интерфейсом управления."""
    db = None

    while True:
        show_menu()
        choice = input("Введите номер действия: ").strip()
        print()

        if choice == "0":
            print("👋 До свидания!")
            if db:
                db.close()
            break

        elif choice == "1":
            print("📌 Создание таблиц в базе данных...")
            create_tables()

        elif choice == "2":
            print("📌 Загрузка данных из JSON-файла...")
            try:
                load_data_from_json("../data/hh_data.json")
            except FileNotFoundError:
                print("❌ Файл ../data/hh_data.json не найден")

        elif choice == "3":
            keyword = input("Введите ключевое слово для поиска компаний: ").strip()
            if keyword:
                companies = get_employer_by_keyword(keyword, per_page=10)
                if companies:
                    print(f"\n✅ Найдено {len(companies)} компаний:")
                    for i, comp in enumerate(companies, 1):
                        print(f"  {i}. {comp['name']} (ID: {comp['company_id']})")
                else:
                    print("❌ Компании не найдены")
            else:
                print("❌ Ключевое слово не может быть пустым")

        elif choice == "4":
            print("📌 Получение вакансий по ID компаний...")
            try:
                vacancies = get_vacancies_by_id()
                if vacancies:
                    print(f"✅ Получено {len(vacancies)} вакансий")
                else:
                    print("❌ Вакансии не найдены или ошибка API")
            except Exception as e:
                print(f"❌ Ошибка: {e}")

        elif choice == "5":
            print("📊 Компании и количество вакансий:")
            if db is None:
                db = DBManager()
            try:
                companies = db.get_companies_and_vacancies_count()
                if companies:
                    for company, count in companies:
                        print(f"  {company}: {count} вакансий")
                else:
                    print("  Нет данных")
            except Exception as e:
                print(f"❌ Ошибка: {e}")

        elif choice == "6":
            print("📊 Все вакансии:")
            if db is None:
                db = DBManager()
            try:
                vacancies = db.get_all_vacancies()
                if vacancies:
                    print(f"  Всего вакансий: {len(vacancies)}")
                    for vac in vacancies[:10]:
                        print(f"  {vac[0]} | {vac[1]} | {vac[2]} - {vac[3]} | {vac[4]}")
                    if len(vacancies) > 10:
                        print(f"  ... и ещё {len(vacancies) - 10} вакансий")
                else:
                    print("  Нет вакансий")
            except Exception as e:
                print(f"❌ Ошибка: {e}")

        elif choice == "7":
            print("💰 Средняя зарплата по всем вакансиям:")
            if db is None:
                db = DBManager()
            try:
                result = db.get_avg_salary()
                if result and result[0]:
                    avg, count = result
                    print(f"  {avg:.2f} руб. (на основе {count} вакансий)")
                else:
                    print("  Нет данных о зарплатах")
            except Exception as e:
                print(f"❌ Ошибка: {e}")

        elif choice == "8":
            print("📊 Вакансии с зарплатой выше средней:")
            if db is None:
                db = DBManager()
            try:
                vacancies = db.get_vacancies_with_higher_salary()
                if vacancies:
                    print(f"  Найдено: {len(vacancies)} вакансий")
                    for vac in vacancies[:10]:
                        print(f"  {vac[1]} | {vac[2]} - {vac[3]} руб.")
                    if len(vacancies) > 10:
                        print(f"  ... и ещё {len(vacancies) - 10} вакансий")
                else:
                    print("  Нет вакансий с зарплатой выше средней")
            except Exception as e:
                print(f"❌ Ошибка: {e}")

        elif choice == "9":
            keyword = input("Введите ключевое слово для поиска вакансий: ").strip()
            if keyword:
                if db is None:
                    db = DBManager()
                try:
                    vacancies = db.get_vacancies_with_keyword(keyword)
                    if vacancies:
                        print(f"  Найдено {len(vacancies)} вакансий с '{keyword}':")
                        for vac in vacancies[:10]:
                            print(f"  {vac[1]} | {vac[2]} - {vac[3]} руб.")
                        if len(vacancies) > 10:
                            print(f"  ... и ещё {len(vacancies) - 10} вакансий")
                    else:
                        print(f"  Вакансий с ключевым словом '{keyword}' не найдено")
                except Exception as e:
                    print(f"❌ Ошибка: {e}")
            else:
                print("❌ Ключевое слово не может быть пустым")

        elif choice == "10":
            print("🚀 Запуск полного цикла...")
            print("  1. Создание таблиц...")
            create_tables()

            print("  2. Загрузка данных из JSON...")
            try:
                load_data_from_json("../data/hh_data.json")
            except FileNotFoundError:
                print("❌ Файл ../data/hh_data.json не найден, пропускаем...")

            if db is None:
                db = DBManager()

            print("\n  3. Анализ данных:")
            print("\n📊 Компании и количество вакансий:")
            try:
                companies = db.get_companies_and_vacancies_count()
                if companies:
                    for company, count in companies:
                        print(f"    {company}: {count} вакансий")
            except Exception as e:
                print(f"    ❌ Ошибка: {e}")

            print("\n💰 Средняя зарплата:")
            try:
                result = db.get_avg_salary()
                if result and result[0]:
                    avg, count = result
                    print(f"    {avg:.2f} руб. (на основе {count} вакансий)")
            except Exception as e:
                print(f"    ❌ Ошибка: {e}")

            print("\n📊 Вакансии с зарплатой выше средней (первые 5):")
            try:
                vacancies = db.get_vacancies_with_higher_salary()
                if vacancies:
                    for vac in vacancies[:5]:
                        print(f"    {vac[1]} | {vac[2]} - {vac[3]} руб.")
                else:
                    print("    Нет вакансий")
            except Exception as e:
                print(f"    ❌ Ошибка: {e}")

            print("\n✅ Полный цикл завершён!")

        else:
            print("❌ Неверный выбор. Пожалуйста, выберите действие от 0 до 10.")

        input("\nНажмите Enter, чтобы продолжить...")


if __name__ == "__main__":
    main()