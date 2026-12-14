#!/bin/bash
FILE=test_book.json
rm -f $FILE

calls $FILE add --name "Svetlana" --phone 550-110 --email stotskaya@edu.spbstu.ru --street "Политехническая улица" --city "СПб" --index "117230"
calls $FILE edit --name "Svetlana" --phone 450-230 --city "Москва"
calls $FILE search --query "Svetlana"
calls $FILE export --file "thanks.py"
calls $FILE remove --name "Svetlana"
