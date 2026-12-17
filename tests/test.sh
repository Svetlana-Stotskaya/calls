#!/bin/bash

FILE="test_book.json"
rm -f "$FILE"

echo "Вызов без обязательных аргументов (сообщение об их отстутствии)"
calls add

echo "Добавление контакта"
calls add --name "Svetlana" --phone 550-110 --email stotskaya@edu.spbstu.ru --street "Политехническая улица" --city "СПб" --index "117230"

echo "Редактирование контакта"
calls edit --name "Svetlana" --phone 450-230 --city "Москва"

echo "Поиск контакта"
calls search --query "Svetlana"

echo "Экспорт контакта"
calls export --file "thanks.txt"

echo "Удаление контакта"
calls remove --name "Svetlana"
