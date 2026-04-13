import csv
from os.path import split
from tokenize import group

#Task 1
# my_dict = {}
#
# for _ in range(5):
#     name = input("Enter student's name:")
#     score = int(input("His score:"))
#     my_dict[name] = score
#
# def avg(my_dict):
#     return sum(my_dict.values()) / len(my_dict)
# avg_score = avg(my_dict)
# print(avg_score)
#
# best_student = ''
# max_score = -1
# for name,score in my_dict.items():
#     if score > max_score:
#         best_student = name
#         max_score = score
# print(f"The best student is {best_student},his score {max_score}")
#
# worst_student = ''
# min_score = 101
# for name,score in my_dict.items():
#     if score < min_score:
#         worst_student = name
#         min_score = score
# print(f"The worst student is {worst_student},his score {min_score}")
#
# above_avg = []
# for name,score in my_dict.items():
#     if score > avg_score:
#         above_avg.append(name)
# print(above_avg)
#
# def get_score(item):
#
#     return item[1]
#
# sorted_students = sorted(my_dict.items(),key = get_score,reverse= True)
# print("Sorted students:",sorted_students)

#Task 2

# llist = [1,2,4,5,5,3,1,3,5,6]
# sort_list = []
# count_list = {}
# repeat_list = set()
#
# for el in llist:
#     if el not in count_list:
#         count_list[el] = 1
#         sort_list.append(el)
#     else:
#         count_list[el] += 1
#         repeat_list.add(el)
# print(sort_list)
# print(count_list)
# print(repeat_list)

#task 3
# dictt = {}
#
# def add(name,quantity,price):
#     dictt[name] = {"quantity": quantity,"price":price}
#
# def update(name):
#     if name in dictt:
#         new_qnt = int(input("Enter new quantity:"))
#         new_price = int(input("Enter new price:"))
#
#         dictt[name] = {"quantity":new_qnt,"price":new_price}
#         print(f"Item updated successfully")
#     else:
#         print("Item is not found")
#
# def remove(name):
#     if name in dictt:
#         del dictt[name]
#         print("Item deleted successfully")
#     else:
#         print("Item is not found")
#
# def search(name):
#     if name in dictt:
#         print(f"Quantity:{dictt[name]['quantity']}")
#         print(f"Price:{dictt[name]['price']}")
#     else:
#         print("Item is not found")
#
# def calculate_total():
#     total = 0
#     for item in dictt.values():
#         total += item['price'] * item['quantity']
#     print(f"Total cost:{total}")
#
# while True:
#     print("""
# 1 - add
# 2 - update
# 3 - remove
# 4 - search
# 5 - total
# 6 - exit
#     """)
#     choice = int(input("Enter number:"))
#
#     if choice == 1:
#         name = input("Enter product name:")
#         quantity = int(input("Enter product quantity:"))
#         price = float(input("Enter product price:"))
#         add(name,quantity,price)
#         print("Item added")
#     elif choice == 2:
#         name = input("Enter product name:")
#         update(name)
#     elif choice == 3:
#         name = input("Enter product name:")
#         remove(name)
#     elif choice == 4:
#         name = input("Enter product name:")
#         search(name)
#     elif choice == 5:
#         calculate_total()
#     elif choice == 6:
#         print("Exit")
#         break
#     else:
#         print("Incorrect number")

# task 4
# students = (
#     ("Alice",20,85),
#     ("Bob",22,92),
#     ("Charlie",19,78),
#     ("Diana",21,95)
#     )
# for name,age,score in students:
#     print(f"Name {name},age {age},score {score}")
# best_student = students[0]
#
# for student in students:
#     if student[2] > best_student[2]:
#         best_student = student
# print("The best student:",best_student)
#
# total = 0
# for student in students:
#     total += student[1]
# avg_age = total / len(students)
# print("Avg age:",avg_age)
#
# llist = []
# user = int(input("Enter number:"))
# for student in students:
#     if student[2] > user:
#         llist.append(student)
# print(llist)

#task 5
# def save_to_file(filename):
#     with open(filename,"w") as f:
#         print("Enter txt(write 'stop' for ending:")
#         while True:
#             line = input()
#             if line.lower() == 'stop':
#                 break
#             f.write(line + "\n")
# def analyze_file(filename):
#     with open(filename,"r") as f:
#         lines = f.readlines()
#
#         f.seek(0)
#         text = f.read()
#
#         words = text.split()
#
#         longest_word = max(words,key = len)
#
#         search_word = input("Enter word to count: ").strip()
#         word_count = text.lower().count(search_word.lower())
#     print(f"Number of lines:{len(lines)}")
#     print(f"Number of words:{len(words)}")
#     print(f"Number of symbols:{len(text)}")
#     print(f"The longest word:{longest_word}")
#     print(f"Word count:{word_count}")
# save_to_file("funny.txt")
# analyze_file("funny.txt")


#Task 5(2)
# def write_to_file(filename):
#     print("Enter the text(enter 'stop' to stop):")
#     with open("file.txt","w") as f:
#         while True:
#             line = input()
#             if line.lower() == "stop":
#                 break
#             f.write(line + "\n")
# def analyze_file(filename):
#     with open("file.txt","r") as f:
#         lines = f.readlines()
#
#     total_lines = len(lines)
#     text = ''.join(lines)
#     words = text.split()
#     total_words = len(words)
#     total_chars = len(text)
#     long_word = max(words,key = len)
#
#     user =input()
#     word_count = words.count(user)
#
#     print("-" * 20)
#     print(f"Всего строк: {total_lines}")
#     print(f"Всего слов: {total_words}")
#     print(f"Всего символов: {total_chars}")
#     print(f"Самое длинное слово: {long_word}")
#     print(f"Слово '{user}' встречается {word_count} раз(а).")
#
#
# # Запуск программы
# file_name = "data.txt"
# write_to_file(file_name)
# analyze_file(file_name)

#Task 6
# import os
#
# def create_folder_report(directory):
#     if not os.path.exists(directory):
#         print("Error:Specified file is not found")
#         return
#
#     all_items = os.listdir(directory)
#
#     files = []
#
#     for f in all_items:
#         path = os.path.join(directory,f)
#
#         if os.path.isfile(path):
#             files.append(f)
#
#     total_files = len(files)
#     extension_count = {}
#
#     for file in files:
#         name,extension = os.path.splitext(file)
#
#         if not extension:
#             extension = "no_extension"
#
#         extension_count[extension] = extension_count.get(extension,0) + 1
#     report_lines = []
#     report_lines.append(f"Directory report:{os.path.abspath(directory)}")
#     report_lines.append(f"Total number of files:{total_files}")
#     report_lines.append("-"*30)
#
#     report_lines.append("Количество файлов по расширениям:")
#     for ext, count in extension_count.items():
#         report_lines.append(f"  {ext}: {count}")
#
#     report_lines.append("-" * 30)
#     report_lines.append("Список всех имен файлов:")
#     for file in files:
#         report_lines.append(f"  - {file}")
#
#     # 5. Сохраняем результат в текстовый файл
#     with open("folder_report.txt", "w", encoding="utf-8") as report_file:
#         report_file.write("\n".join(report_lines))
#
#     print("Программа завершена. Отчет сохранен в 'folder_report.txt'.")
#
#
# # Запуск программы для текущей папки ('.') или укажи свой путь
# create_folder_report('.')

#Task 7

# students = []
# students.append("name,group,score")
# students.append("Ali,CS-101,85")
# students.append("Sabina,CS-102,90")
# students.append("Arman,CS-103,78")
# students.append("Aida,CS-101,88")
# students.append("Nurlan,CS-104,91")
#
# with open("fine.txt","w") as f:
#     f.write("\n".join(students))
#
# def read():
#     with open("fine.txt","r") as f:
#         lines = f.readlines()
#         for line in lines:
#             print(line,end="")
# read()
#
# def avg():
#     with open("fine.txt","r") as f:
#         total = 0
#         count = 0
#         lines = f.readlines()
#         for line in lines[1:]:
#             parts = line.split(',')
#             total += int(parts[2])
#             count +=1
#         print(f"\nAVG:{total / count}")
#
#
# def top3():
#     students = []
#     with open("fine.txt","r") as f:
#         lines = f.readlines()
#         for line in lines[1:]:
#             parts = line.split(",")
#             students.append((parts[0],int(parts[2])))
#         students.sort(key=lambda x:x[1],reverse = True)
#         print(students[:3])
#
# def filter_above_average(input_file, output_file):
#     students = []
#     total = 0
#     count = 0
#
#     with open(input_file, "r") as f:
#         lines = f.readlines()
#
#     for line in lines[1:]:
#         parts = line.strip().split(",")
#         name = parts[0]
#         group = parts[1]
#         score = int(parts[2])
#
#         students.append((name, group, score))
#         total += score
#         count += 1
#
#     average = total / count
#
#     filtered = [
#         f"{name},{group},{score}"
#         for name, group, score in students
#         if score > average
#     ]
#
#     with open(output_file, "w") as f:
#         f.write("name,group,score\n")
#         f.write("\n".join(filtered))
#
# filter_above_average("fine.txt", "above_average.csv")
#
# def print_report(count, average, filtered, best_student, group_data):
#     report = []
#
#     report.append("SUMMARY REPORT")
#     report.append("----------------")
#     report.append(f"Total students: {count}")
#     report.append(f"Average score: {average:.2f}")
#     report.append(f"Above average: {len(filtered)}")
#
#     report.append("")
#     report.append(f"Best student: {best_student[0]} ({best_student[2]})")
#
#     report.append("")
#     report.append("Average by group:")
#
#     for group, (total_g, count_g) in group_data.items():
#         avg_g = total_g / count_g
#         report.append(f"{group}: {avg_g:.2f}")
#
#     print("\n".join(report))
#
# filter_above_average("fine.txt", "above_average.csv")
# print_report()

#Task8
# import json
#
# def load_contacts():
#     try:
#         with open("contacts.json", "r") as f:
#             return json.load(f)
#     except FileNotFoundError:
#         return []
#
# def save_contacts(contacts):
#     with open("contacts.json", "w") as f:
#         json.dump(contacts, f, indent=4)
#
# def add_contact(name, phone, email):
#     contacts = load_contacts()
#
#     new_contact = {
#         "name": name,
#         "phone": phone,
#         "email": email
#     }
#
#     contacts.append(new_contact)
#     save_contacts(contacts)
#
# def search_contact(name):
#     contacts = load_contacts()
#
#     for contact in contacts:
#         if contact["name"].lower() == name.lower():
#             return contact
#
#     return "Contact not found"
#
# def update_contact(name, new_phone=None, new_email=None):
#     contacts = load_contacts()
#
#     for contact in contacts:
#         if contact["name"].lower() == name.lower():
#
#             if new_phone is not None:
#                 contact["phone"] = new_phone
#
#             if new_email is not None:
#                 contact["email"] = new_email
#
#             save_contacts(contacts)
#             return "Contact updated"
#
#     return "Contact not found"
#
# def show_all_contacts():
#     contacts = load_contacts()
#
#     for contact in contacts:
#         print(f"{contact['name']} | {contact['phone']} | {contact['email']}")
#
# add_contact("Ali", "12345", "ali@mail.com")
# add_contact("Aida", "67890", "aida@mail.com")
#
# print(search_contact("Ali"))
#
# update_contact("Ali", new_phone="99999")
#
# show_all_contacts()