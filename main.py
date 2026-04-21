"""
Интерактивный тестовый модуль для ручных HTTP-запросов из консоли.
"""

import json
import requests
from colorama import init, Fore, Style
from http_client import get as http_get, post as http_post
from country_info import get_country_by_name

init(autoreset=True)

def _input_pairs(prompt_key: str, prompt_value: str) -> dict:
    """Последовательно запрашивает пары ключ-значение. Пустой ключ — завершение."""
    result = {}
    while True:
        key = input(prompt_key).strip()
        if not key:
            break
        value = input(prompt_value).strip()
        result[key] = value
    return result


def _print_response(response: requests.Response):
    print(f"\n{'=' * 50}")
    print(f"  Статус:  {response.status_code} {response.reason}")
    print(f"  Время:   {response.elapsed.total_seconds():.3f}s")
    print(f"  Заголовки:")
    for key, value in response.headers.items():
        print(f"    {key}: {value}")

    print(f"  Тело ответа:")
    try:
        pretty = json.dumps(response.json(), indent=2, ensure_ascii=False)
        print(pretty)
    except (json.JSONDecodeError, ValueError):
        text = response.text
        print(text[:2000] + ("..." if len(text) > 2000 else ""))
    print('=' * 50)


def do_get(url: str):
    if not url:
        url = input("\nURL: ").strip()
        if not url:
            print("URL не указан.")
            return

    print("Заголовки (пустая строка — пропустить):")
    headers = _input_pairs("  Ключ: ", "  Значение: ")

    print(f"\n→ GET {url}")
    try:
        response = http_get(url, headers=headers or None)
        _print_response(response)
    except Exception as e:
        print(f"❌ Ошибка: {e}")


def do_post():
    url = input("\nURL: ").strip()
    if not url:
        print("URL не указан.")
        return

    print("Заголовки (пустая строка — пропустить):")
    headers = _input_pairs("  Ключ: ", "  Значение: ")

    print("Тело запроса — пары ключ-значение (пустая строка — завершить):")
    body = _input_pairs("  Ключ: ", "  Значение: ")

    print(f"\n→ POST {url}")
    if body:
        print(f"  body: {json.dumps(body, ensure_ascii=False)}")
    try:
        response = http_post(url, json_body=body or None, headers=headers or None)
        _print_response(response)
    except Exception as e:
        print(f"❌ Ошибка: {e}")

def do_random_dog():
    url = "https://dog.ceo/api/breeds/image/random"
    try:
        response = http_get(url)
        data = response.json()

        line = Fore.BLUE + "─" * 52 + Style.RESET_ALL
        print(f"\n{line}")
        if data.get("status") == "success":
            print(f"  {Fore.YELLOW}🐕 Случайная собака:{Style.RESET_ALL}")
            print(f"  {Fore.CYAN}{Style.BRIGHT}{data['message']}{Style.RESET_ALL}")
        else:
            print(f"  {Fore.RED}❌ Ошибка API: {data}{Style.RESET_ALL}")
        print(line + "\n")

    except Exception as e:
        print(f"{Fore.RED}❌ Ошибка запроса: {e}{Style.RESET_ALL}")


def main():
    menu = f"""
╔════════════════════════════╗
║   Тестовый HTTP-клиент     ║
╠════════════════════════════╣
║  1. GET-запрос             ║
║  2. POST-запрос            ║
║  3. Информация по стране   ║
║  4. 🐕 Случайная собака    ║
║  0. Выход                  ║
╚════════════════════════════╝"""

    while True:
        print(menu)
        choice = input("Выбор: ").strip()

        if choice == "1":
            do_get('')
        elif choice == "2":
            do_post()
        elif choice == "3":
            get_country_by_name(input("Введите название страны: "))
        elif choice == "4":
            do_random_dog()
        elif choice == "0":
            print("Пока!")
            break
        else:
            print("Неверный ввод, введите 1, 2, 3, 4 или 0.")


if __name__ == "__main__":
    main()
