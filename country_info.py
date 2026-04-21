"""
Модуль для получения и красивого вывода информации о стране.
Использует REST Countries API (https://restcountries.com).
"""

import json
from colorama import init, Fore, Style
from http_client import get as http_get

# Инициализация colorama (обходимо для корректной работы на Windows)
init(autoreset=True)

API_URL = "https://restcountries.com/v3.1/name"

# Цветовые псевдонимы
C_TITLE = Fore.CYAN + Style.BRIGHT
C_LABEL = Fore.YELLOW
C_VALUE = Fore.WHITE
C_LINE  = Fore.BLUE + Style.DIM
C_KEY   = Fore.GREEN
C_STR   = Fore.RED
C_NUM   = Fore.MAGENTA
C_BOOL  = Fore.CYAN
C_NULL  = Fore.BLACK + Style.DIM
C_ERR   = Fore.RED + Style.BRIGHT
C_FLAG  = Fore.YELLOW + Style.BRIGHT
C_RESET = Style.RESET_ALL


def get_country_by_name(name: str) -> dict | None:
    """
    Получает информацию о стране по названию и выводит её в консоль
    в структурированном виде. Возвращает сырой JSON или None при ошибке.
    """
    url = f"{API_URL}/{name}"

    try:
        response = http_get(url)
    except Exception as e:
        print(f"{C_ERR}❌ Ошибка запроса: {e}{C_RESET}")
        return None

    data = response.json()
    if not data:
        print(f"{C_ERR}❌ Страна «{name}» не найдена.{C_RESET}")
        return None

    country = data[0]
    _print_country(country)
    return country


def _row(label: str, value: str) -> str:
    return f"  {C_LABEL}{label:<24}{C_RESET}{C_VALUE}{value}{C_RESET}"


def _colorize_json(obj, indent: int = 0) -> str:
    """Рекурсивно раскрашивает JSON-структуру."""
    sp = "  "
    pad = sp * indent

    if obj is None:
        return f"{C_NULL}null{C_RESET}"
    if isinstance(obj, bool):
        return f"{C_BOOL}{str(obj).lower()}{C_RESET}"
    if isinstance(obj, int) or isinstance(obj, float):
        return f"{C_NUM}{obj}{C_RESET}"
    if isinstance(obj, str):
        return f'{C_STR}"{obj}"{C_RESET}'

    if isinstance(obj, list):
        if not obj:
            return "[]"
        lines = [f"{pad}["]
        for i, item in enumerate(obj):
            comma = "," if i < len(obj) - 1 else ""
            lines.append(f"{pad}{sp}{_colorize_json(item, indent + 1)}{comma}")
        lines.append(f"{pad}]")
        return "\n".join(lines)

    if isinstance(obj, dict):
        if not obj:
            return "{}"
        lines = [f"{pad}{{"]
        items = list(obj.items())
        for i, (k, v) in enumerate(items):
            comma = "," if i < len(items) - 1 else ""
            val_str = _colorize_json(v, indent + 1)
            lines.append(f'{pad}{sp}{C_KEY}"{k}"{C_RESET}: {val_str}{comma}')
        lines.append(f"{pad}}}")
        return "\n".join(lines)

    return str(obj)


def _print_country(c: dict):
    """Выводит информацию о стране в читаемом виде с цветами."""

    name = c.get("name", {}).get("common", "?")
    official = c.get("name", {}).get("official", "?")
    capital = ", ".join(c.get("capital", ["—"]))
    region = c.get("region", "—")
    subregion = c.get("subregion", "—")
    population = c.get("population", 0)
    area = c.get("area", 0)
    languages = ", ".join(c.get("languages", {}).values()) or "—"
    currencies = c.get("currencies", {})
    currency_str = ", ".join(
        f"{v.get('name', '?')} ({v.get('symbol', '')})" for v in currencies.values()
    ) or "—"
    timezone = ", ".join(c.get("timezones", [])) or "—"
    continents = ", ".join(c.get("continents", [])) or "—"
    borders = ", ".join(c.get("borders", [])) or "—"
    cca2 = c.get("cca2", "—")
    cca3 = c.get("cca3", "—")
    flag_emoji = c.get("flag", "")

    line = C_LINE + "─" * 52 + C_RESET

    print(f"\n{C_FLAG}{flag_emoji}  {C_TITLE}{name}  {C_FLAG}{flag_emoji}{C_RESET}")
    print(line)
    print(_row("Официальное название", official))
    print(_row("Столица", capital))
    print(_row("Континент", continents))
    print(_row("Регион", region))
    print(_row("Субрегион", subregion))
    print(_row("Население", f"{population:,}"))
    print(_row("Площадь (км²)", f"{area:,.2f}"))
    print(_row("Языки", languages))
    print(_row("Валюты", currency_str))
    print(_row("Часовые пояса", timezone))
    print(_row("Границы", borders))
    print(_row("Код (CCA2 / CCA3)", f"{cca2} / {cca3}"))
    print(line)

    #print(f"\n  {C_TITLE}📋 Полный JSON:{C_RESET}")
    #print(_colorize_json(c))
    #print()


if __name__ == "__main__":
    while True:
        name = input("\nВведите название страны (или 'q' для выхода): ").strip()
        if name.lower() == "q":
            break
        if name:
            get_country_by_name(name)
