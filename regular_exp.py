from pprint import pprint
import re
# читаем адресную книгу в формате CSV в список contacts_list
import csv

with open("phonebook_raw.csv", encoding="utf-8") as f:
  rows = csv.reader(f, delimiter=",")
  contacts_list = list(rows)
#pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ
# ваш код
for contact in contacts_list[1:]:
    join_contact = " ".join(contact[:3])
    split_contact = join_contact.split(" ")[:3]
    #print(split_contact)
    contact[0] = ''
    contact[1] = ''
    contact[2] = ''
    if len(split_contact)==3:
        contact[0] = split_contact[0]
        contact[1] = split_contact[1]
        contact[2] = split_contact[2]
    elif len(split_contact)==2:
        contact[0] = split_contact[0]
        contact[1] = split_contact[1]
    #print(contact)

def phone_for_pattern(text):
    if not text:
        return text
    phone_pattern = r"(\+7|8)?\s*\(?(\d{3})\)?[-\s]*(\d{3})[-\s]*(\d{2})[-\s]*(\d{2})(?:\s*\(?(доб\.?)\s*(\d+)\)?)?"
    def replacement(match):
        result = f"+7({match.group(2)}){match.group(3)}-{match.group(4)}-{match.group(5)}"
        if match.group(6) and match.group(7):
            result += f" доб.{match.group(7)}"
        return result
    return re.sub(phone_pattern, replacement, text)

'''
# Проверяем работу функции на разных форматах
test_phones = [
    "+7 123 456-78-90",
    "8(123)4567890",
    "+71234567890",
    "1234567",  # Неправильный формат (мало цифр)
    "+7 123 456-78-90 доб.1234",
    "8(123)4567890 доб. 4321",
    "+71234567890 доб.9999",
    "12345678901",  # Слишком много цифр
    "",  # Пустая строка
    None,  # None
]

for phone in test_phones:
    result = phone_for_pattern(phone)
    print(f"Было: {phone}")
    print(f"Стало: {result}")
    print("-" * 50)
    
'''

for contact in contacts_list[1:]:
    if len(contact) > 5:  # проверяем, что есть поле с телефоном
        contact[5] = phone_for_pattern(contact[5])

data = {}
for contact in contacts_list[1:]:
    key = (contact[0], contact[1])
    if key not in data:
        data[key] = contact.copy()
    else:
        existing = data[key]
        for index, value in enumerate(contact):
            if existing[index] == '' and value!='':
                existing[index] = value
resulting_contacts = [contacts_list[0]] + list(data.values())

# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV

with open("phonebook_fix.csv", "w", encoding="utf-8") as f:
  datawriter = csv.writer(f, delimiter=',')
  # Вместо contacts_list подставьте свой список
  datawriter.writerows(resulting_contacts)