#!/usr/bin/env python3

class Contact:
    """
    Класс для контактов.
    """
    def __init__(self, name, phone, email):
        """
        Метод-конструктор класса Contact.
        :param name: Имя человека.
        :param phone: Телефон этого человека.
        :param email: E-mail этого человека.
        """
        self._name = name
        self._phone = phone
        self._email = email

    @property
    def name(self):
        """
        Метод, возвращающий имя.
        :return: Имя человека.
        """
        return self._name

    @property
    def phone(self):
        """
        Метод, возвращающий номер телефона.
        :return: Телефон человека.
        """
        return self._phone

    @property
    def email(self):
        """
        Метод, возвращающий email.
        :return: Email человека.
        """
        return self._email

    def __str__(self):
        """
        Метод, возвращающий строку с описанием контактов данного человека.
        :return: Строка с данными о человеке.
        """
        return f"Имя: {self._name}, Телефон: {self._phone}, Email: {self._email}"

    def to_dict(self):
        """
        Класс, формирующий словарь из переменных self._name, self._phone и self._email.
        :return: Полученный словарь.
        """
        return {"name": self._name, "phone": self._phone, "email": self._email}

    @classmethod
    def from_dict(cls, data):
        """
        Классовый метод, создающий объект класса из словаря.
        :param data: Словарь с данными о контактах человека.
        :return: Новый объект класса Contact.
        """
        return cls(data.get("name", ""), data.get("phone", ""), data.get("email", ""))
