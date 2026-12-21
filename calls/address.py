#!/usr/bin/env python3

class Address:
    """
    Класс для работы с адресом людей (улица, город и индекс).
    """
    def __init__(self, name, street, city, index):
        """
        Метод-конструктор класса Address.
        :param name: Имя человека, живущего по этому адресу.
        :param street: Улица.
        :param city: Город.
        :param index: Индекс.
        """
        self._name = name
        self._street = street
        self._city = city
        self._index = index

    @property
    def name(self):
        """
        Метод, возвращающий имя.
        :return: Имя человека.
        """
        return self._name

    @property
    def street(self):
        """
        Метод, возвращающий улицу.
        :return: Улица, где живёт человек.
        """
        return self._street

    @street.setter
    def street(self, value):
        """
        Метод, позволяющий установить новую улицу для проживания человека.
        :param value: Новая улица.
        :return: None
        """
        self._street = value

    @property
    def city(self):
        """
        Метод, возвращающий город.
        :return: Город, где живёт человека.
        """
        return self._city

    @city.setter
    def city(self, value):
        """
        Метод, позволяющий установить новый город для проживания человека.
        :param value: Новый город.
        :return: None
        """
        self._city = value

    @property
    def index(self):
        """
        Метод, возвращающий индекс.
        :return: Индекс дома человека.
        """
        return self._index

    @index.setter
    def index(self, value):
        """
        Метод, позволяющий установить новый индекс для проживания человека.
        :param value: Новый индекс.
        :return: None
        """
        self._index = value

    def __str__(self):
        """
        Метод, возвращающий строку с описанием адреса данного человека.
        :return: Строка с данными об адресе.
        """
        return f"{self._name} живёт по адресу: город {self._city}, {self._street}, {self._index}."

    def to_dict(self):
        """
        Класс, формирующий словарь из переменных self._name, self._street, self._city и self._index.
        :return: Полученный словарь.
        """
        return {"name": self._name, "street": self._street, "city": self._city, "index": self._index}

    @classmethod
    def from_dict(cls, data):
        """
        Классовый метод, создающий объект класса из словаря.
        :param data: Словарь с данными об адресе человека.
        :return: Новый объект класса Address.
        """
        return cls(data.get("name", ""), data.get("city", ""), data.get("street", ""), data.get("index", ""))
