"""
HTTP-клиент: обёртки над requests с базовой проверкой статуса.
"""

import requests


def get(url: str, params: dict = None, headers: dict = None, timeout: int = 10) -> requests.Response:
    """
    Выполняет GET-запрос и проверяет статус ответа.

    :raises requests.HTTPError: если статус-код не 2xx.
    :raises requests.RequestException: при сетевой ошибке.
    """
    response = requests.get(url, params=params, headers=headers, timeout=timeout)
    response.raise_for_status()
    return response


def post(url: str, json_body: dict = None, data: dict = None, headers: dict = None, timeout: int = 10) -> requests.Response:
    """
    Выполняет POST-запрос и проверяет статус ответа.

    :raises requests.HTTPError: если статус-код не 2xx.
    :raises requests.RequestException: при сетевой ошибке.
    """
    response = requests.post(url, json=json_body, data=data, headers=headers, timeout=timeout)
    response.raise_for_status()
    return response
