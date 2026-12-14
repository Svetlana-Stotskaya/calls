# calls
Пакет и CLI-приложение для управления книгов адресов и контактов.
Программа позволяет записывать контакты и адреса в адресную книгу, хранить, изменять и удалять их.

### Требования
Используются библиотеки argparse и json.

### Установка
Создаётся виртуальное окружение и устанавливается пакет:
'''bash
python3 -m venv venv
source venv/bin/activate
pip install -e .
'''

### Использование
Справка по всем командам
'''bash
calls --help
'''
Добавление контакта
'''bash
calls add --name "Svetlana" --phone 550-110 --email stotskaya@edu.spbstu.ru --street "Политехническая улица" --city "СПб" --index "117230"
'''
Изменение контакта
'''bash
calls edit --name "Svetlana" --phone 450-230 --city "Москва"
'''
Поиск контакта
'''bash
calls search --query "Svetlana"
'''
Удаление контакта
'''bash
calls remove --name "Svetlana"
'''
Экспорт в файл
'''bash
calls export --file "thanks.py"
'''

### Автор
Светлана Стоцкая, 2 курс СПбПУ, Биоинженерия и биоинформатика, stotskaya@edu.spbstu.ru
