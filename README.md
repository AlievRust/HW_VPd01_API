# Тестовый HTTP-клиент (учебный проект)

Интерактивная консольная утилита для ручных HTTP-запросов и просмотра информации из публичных API.

## Установка

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux/Mac

pip install -r requirements.txt
```

## Запуск

```bash
python main.py
```

## Меню

| # | Действие | Описание |
|---|----------|----------|
| 1 | GET-запрос | Ввод URL → ввод заголовков → ответ сервера |
| 2 | POST-запрос | Ввод URL → заголовки → тело (ключ-значение) → ответ сервера |
| 3 | Информация по стране | Ввод названия → карточка страны с цветным выводом (REST Countries API) |
| 4 | 🐕 Случайная собака | Случайная ссылка на фото собаки (Dog CEO API) |
| 0 | Выход | — |

## Структура проекта

```
├── main.py            — точка входа, меню, интерактивные сценарии
├── http_client.py     — обёртки get()/post() с проверкой статуса
├── country_info.py    — get_country_by_name(), цветной вывод JSON
└── requirements.txt   — зависимости (requests, colorama)
```

## Импорт country_info в свой код

```python
from country_info import get_country_by_name

get_country_by_name("Japan")
```
