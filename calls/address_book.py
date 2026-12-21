#!/usr/bin/env python3

import json

from .contact import Contact
from .address import Address

class AddressBook:
    """
    Класс для хранения, удаления, редактирования и поиска контактов и адресов.
    """
    def __init__(self, storage_file = "addressbook.json"):
        """
        Метод-конструктор класса AddressBook.
        :param storage_file: Файл для записи данных программы, чтобы они не исчезли после закрытия.
        """
        self._file = storage_file
        self._contacts = []
        self._addresses = []
        self.load_data()

    def load_data(self):
        """
        Метод, восстанавливающий данные адресной книги после открытия программы заново.
        :return: None
        """
        try:
            with open(self._file, "r", encoding = "utf-8") as file:
                data = json.load(file)
                for contact in data.get("contacts", []):
                    self._contacts.append(Contact.from_dict(contact))
                for addr in data.get("addresses", []):
                    self._addresses.append(Address.from_dict(addr))
        except FileNotFoundError:
            self._contacts = []
            self._addresses = []

    def save_contacts(self):
        """
        Сохраняет контакты в отдельный файл.
        :return: None
        """
        required_data = {"contacts": [contact.to_dict() for contact in self._contacts],
                         "addresses": [addr.to_dict() for addr in self._addresses]}
        with open(self._file, "w", encoding = "utf-8") as file:
            json.dump(required_data, file, ensure_ascii = False, indent = 2)

    def find_address_by_name(self, name):
        """
        Ищет адрес человека по его имени.
        :param name: Имя человека.
        :return: Найденный адрес человека.
        """
        for addr in self._addresses:
            if addr.name == name:
                return addr
        return None

    def add_contact(self, name, phone, email, street = None, city = None, index = None):
        """
        Добавляет новый контакт в книгу контактов.
        :param name: Имя человека.
        :param phone: Телефон человека.
        :param email: Email человека.
        :param street: Улица, на которой живёт человек.
        :param city: Город проживания человека.
        :param index: Индекс дома, где живёт человек.
        :return: Строка с сообщением, что контакт добавлен.
        """
        for contact in self._contacts:
            if contact.name == name:
                return f"Контакт с именем {name} уже существует."
        self._contacts.append(Contact(name, phone, email))
        if street or city or index:
            existing_address = self.find_address_by_name(name)
            if existing_address:
                existing_address.street = street
                existing_address.city = city
            else:
                self._addresses.append(Address(name, street or "", city or "", index or ""))
        self.save_contacts()
        return f"Контакт {name} добавлен."

    def delete_contact(self, name):
        """
        Удаляет контакт данного человека.
        :param name: Имя человека.
        :return: Строка с сообщением, что контакт удалён (или с сообщением, что контакт не найден).
        """
        contact_found = False
        for contact in self._contacts:
            if contact.name == name:
                self._contacts.remove(contact)
                contact_found = True
                break
        if contact_found:
            addr = self.find_address_by_name(name)
            if addr:
                self._addresses.remove(addr)
            self.save_contacts()
            return f"Контакт {name} удалён."
        return f"Контакт с  именем {name} не найден."

    def find_contacts(self, some_data):
        """
        Ищет в данном тексте контакты (по имени или по телефону).
        :param some_data: Текст, в котором надо найти контакты людей.
        :return: Список найденных контактов.
        """
        found = []
        for contact in self._contacts:
            if contact.name in some_data or contact.phone in some_data:
                found.append(contact)
        return found

    def edit_contact(self, name, new_phone = None, new_email = None, new_street = None, new_city = None, new_index = None):
        """
        Изменяет контакт, заменяя старые значения переменных на новые.
        :param name: Имя человека.
        :param new_phone: Новый телефон человека.
        :param new_email: Новый email человека.
        :param new_street: Новая улица, на которой живёт человек.
        :param new_city: Новый город проживания человека.
        :param new_index: Новый индекс дома, где живёт человек.
        :return: Строка с сообщением об изменении контакта (или с сообщением о том, что контакт не найден).
        """
        contact_to_edit = None
        for contact in self._contacts:
            if contact.name == name:
                contact_to_edit = contact
                break
        if not contact_to_edit:
            return f"Контакт с именем '{name}' не найден."
        if new_phone:
            contact_to_edit.phone = new_phone
        if new_email:
            contact_to_edit.email = new_email
        if new_street or new_city or new_index:
            addr = self.find_address_by_name(name)
            if addr:
                if new_street:
                    addr.street = new_street
                if new_city:
                    addr.city = new_city
                if new_index:
                    addr.index = new_index
            else:
                self._addresses.append(Address(name, new_street or "", new_city or "", new_index or ""))
        self.save_contacts()
        return f"Данные контакта {name} изменены."

    def export(self, filepath):
        """
        Записывает контакты в данный файл.
        :param filepath: Путь до файла.
        :return: Сообщение о прошедшем экспорте или об ошибке экспорта.
        """
        try:
            with open(filepath, "w", encoding = "utf-8") as file:
                for contact in self._contacts:
                    addr = self.find_address_by_name(contact.name)
                    if addr:
                        addr_str = str(addr)
                    else:
                        addr_str = "Адрес не указан!"
                    file.write(f"Имя: {contact.name}; Телефон: {contact.phone}; Email: {contact.email}; Адрес: {addr_str}\n")
            return f"Данные экспортированы в {filepath}."
        except Exception as e:
            return f"Ошибка при экспорте: {e}."
