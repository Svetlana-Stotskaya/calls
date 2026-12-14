#!/usr/bin/env python

import argparse
import calls

if __name__ == "__main__":
    book = AddressBook()
    parser = argparse.ArgumentParser(description = "Программа, позволяющая записывать контакты и адреса в адресную книгу, хранить, изменять и удалять их.")
    subparsers = parser.add_subparsers(dest = "command", help = "Доступные команды")
    parser_addr = subparsers.add_parser("add", help = "Доступные команды")
    parser_addr.add_argument("-n", "--name", required = True, help = "Имя человека")
    parser_addr.add_argument("-p", "--phone", required = True, help = "Телефон человека")
    parser_addr.add_argument("-e", "--email", required = True, help = "Email человека")
    parser_addr.add_argument("-c", "--city", help = "Город проживания")
    parser_addr.add_argument("-s", "--street", help = "Улица проживания")
    parser_addr.add_argument("-i", "--index", help = "Индекс места проживания")

    parser_remove = subparsers.add_parser("remove", help = "Удалить контакт")
    parser_remove.add_argument("-q", "--query", required = True, help = "Имя человека")

    parser_search = subparsers.add_parser("search", help = "Поиск контакта")
    parser_search.add_argument("-q", "--query", required = True, help = "Имя или телефон человека")

    parser_edit = subparsers.add_parser("edit", help = "Редактировать контакт")
    parser_edit.add_argument("-n", "--name", required = True, help = "Имя человека")
    parser_edit.add_argument("-p", "--phone", help = "Новый телефон человека")
    parser_edit.add_argument("-e", "--email", help = "Новый email человека")
    parser_edit.add_argument("-c", "--city", help = "Новый город")
    parser_edit.add_argument("-s", "--street", help = "Новая улица")
    parser_edit.add_argument("-i", "--index", help = "Новый индекс")

    parser_export = subparsers.add_parser("export", help = "Экспорт в файл")
    parser_export.add_argument("-f", "--file", default = "export.txt", help = "Имя файла")

    args = parser.parse_args()
    if args.command == "add":
        print(book.add_contact(args.name, args.phone, args.email, args.city, args.street, args.index))
    elif args.command == "remove":
        print(book.remove_contact(args.name))
    elif args.command == "search":
        results = book.search_contacts(args.query)
        if results:
            print("Результаты поиска:")
            for result in results:
                contact = result["contact"]
                address = result["address"]
                print(f"Имя: {contact.name}; Телефон: {contact.phone}; Адрес: {contact.email}")
                if address:
                    print(f"Адрес: {address}")
    elif args.command == "edit":
        print(book.edit_contact(args.name, args.phone, args.email, args.city, args.street, args.index))
    elif args.command == "export":
        print(book.export_contact(args.file))
    else:
        parser.print_help()
