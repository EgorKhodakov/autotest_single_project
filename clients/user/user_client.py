from httpx import Response

from clients.api_client import APIClient

class UserClient(APIClient):

    def create_user_api(self, request) -> Response:
        """
        Метод выполняет создание пользователя
        :param request:
        :return: ответ от сервера в виде httpx Response
        """
        return self.post("/user", json = request)

    def create_user_with_list_api(self, request) -> Response:
        """
        Метод выполняет создание списка пользователей
        :param request:
        :return: ответ от сервера в виде httpx Response
        """
        return self.post("/user/createWithList", json = request)

    def create_user_with_array_api(self, request) -> Response:
        """
        Метод выполняет создание списка пользователей
        :param request:
        :return: ответ от сервера в виде httpx Response
        """
        return self.post("/user/createWithArray", json = request)

    def login_user_api(self, request) -> Response:
        """
        Метод выполняет логин пользователя
        :param request:
        :return: ответ от сервера в виде httpx Response
        """
        return self.get("/user/login", params = request)

    def get_user_with_username_api(self, username) -> Response:
        """
        Метод для получения пользователя по username
        :param username: имя пользователя
        :return: ответ от сервера в виде httpx Response
        """
        return self.get(f"/user/{username}")

    def user_logout(self) -> Response:
        """
        Метод для разлогина пользователя
        :return: ответ от сервера в виде httpx Response
        """
        return self.get("/user/logout")

    def update_user_api(self, username, request) -> Response:
        """
        Метод выполняет обновление данных пользователя
        :param username: username: имя пользователя
        :param request:
        :return: ответ от сервера в виде httpx Response
        """
        return self.put(f"/user/{username}", json = request)

    def delete_user_api(self, username) -> Response:
        """
        Метод выполняет удаление пользователя
        :param username:
        :return: ответ от сервера в виде httpx Response
        """
        return self.delete(f"/user/{username}")





