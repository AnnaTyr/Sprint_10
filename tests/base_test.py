from copy import copy


class BaseTest:
    errors_list = []

    @classmethod
    def clear_errors_list(cls):
        """Метод по очистке списка ошибок"""
        cls.errors_list.clear()

    def assert_errors(self, errors_list: list):
        """Метод по проверке списка ошибок в конце теста (мягкий ассерт)

        :param errors_list: список ошибок
        """
        errors = copy(errors_list)
        self.errors_list.clear()
        assert not errors, "\n".join(errors)
