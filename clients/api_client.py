from typing import Any

from httpx import Client, Response, QueryParams, URL
from httpx._types import RequestData, RequestFiles, HeaderTypes


class APIClient:
    def __init__(self, client: Client):
        self.client = client
        self.base_url = client.base_url

    def get(self, url: URL | str, params: QueryParams | None = None) -> Response:
        """
        Выполняет Get запрос
        :param url: url адрес запроса
        :param params: query параметры запроса
        :return: объект типа httpx Response
        """
        return self.client.get(url, params=params)

    def post(self,
             url: URL | str,
             json: Any | None = None,
             data: RequestData | None = None,
             files: RequestFiles | None = None,
             ) -> Response:
        """
        Выполняет post запрос
        :param url: url адрес запроса
        :param json: данные в формате json
        :param data: Форматированные данные формы (например, application/x-www-form-urlencoded).
        :param files: файлы для загрузки на сервер
        :return: объект типа httpx Response
        """
        return self.client.post(url, json=json, data=data, files=files)

    def put(self, url: URL | str,  json: Any | None = None, data: RequestData | None = None,
            ) -> Response:
        """
        Выполняет put запрос
        :param url: url адрес запроса
        :param json: данные в формате json
        :param data: Форматированные данные формы (например, application/x-www-form-urlencoded).
        :return: объект типа httpx Response
        """
        return self.client.put(url, json = json, data=data)

    def delete(self, url: URL | str, header: HeaderTypes | None = None ) -> Response:
        """
        Выполняет Delete запрос
        :param url: url адрес запроса
        :param header: заголовки запроса - headers
        :return: объект типа httpx Response
        """
        return self.client.delete(url, headers=header)
