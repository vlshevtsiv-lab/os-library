import os
import time

print("ДЕМОНСТРАЦІЯ БІБЛІОТЕКИ OS")
print("-" * 30)
current_dir = os.getcwd()
print(f"1. Який наш робочий каталог? -> {current_dir}")
time.sleep(1)

new_folder = "python_created_folder"
print(f"\n2. Спроба створити нову папку: '{new_folder}'...")
try:
    os.mkdir(new_folder)
    print(f"folder '{new_folder}' created! Look over it in file maneger!")
except FileExistsError:
    print(f" folder '{new_folder}' already exists. Skipping creating.")
    time.sleep(1)

renamed_folder = "Python_rename"

print(f"\n3. Attempt to rename folder: '{new_folder}' to '{renamed_folder}'...")

try:
     os.rename(new_folder, renamed_folder)
     print(f" Folder renamed! Now irs called '{renamed_folder}'.")
except FileNotFoundError:
     print(f"Error: Folder '{new_folder}' not found for renaming.")
time.sleep(1)


print(f"\n4. Attempt to delete folder: '{renamed_folder}'...")

try:
    os.rmdir(renamed_folder)
    print(f" Folder '{renamed_folder}' successfuly deleted. Like it was never there!")
except FileNotFoundError:
    print(f" Error: Folder '{renamed_folder}' already deleted or does not exist.")
except OSError:
    print(f" Error: Folder '{renamed_folder}' not empty. Deleting only empty folders!")
print("-" * 30) 

secret_file = "sekret_shchodennyk.txt"

print("\n ДЕМОНСТРАЦІЯ РОБОТИ 3 ФАЙЛАМИ (СЕКРЕТНИЙ ЩОДЕННИК)")
print("-" * 30)

secret_entry = input("Введи свій сьогоднішній секрет: ")

with open(secret_file, 'w', encoding='utf-8') as file:
    file.write(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] My secret: {secret_entry}\n")
print(f" Secret written into file '{secret_file}'. Old thing was deleted.")

time.sleep(1)

print(f"\nпрочитати секрет з файлу '{secret_file}' ... ")
try:
    with open(secret_file, 'r'encoding='uft-8') as file:
        content = file.read()
        print("--- Вміст Секретного Щоденника ---")
        print(content.strip())
        print("--------------------------------")
    print("Secret successfuly read!")
except FileNotFoundError:
        print(f"Помилка: Файл '{secret_file}' не знайдено.")
print("-" * 30)



#        6767            6767676767676667676767
#     6767676767         677676767667676766767
#    6767     6767                       6767
#   6767       6767                     6767
#   6767                               6767
#   6767                              6767
#   676767676767                     6767
#   6767      6767                  6767
#   6767       6767                6767
#    7676    76767                6767
#     6767676767                 6767

# TODO_FILE = "spravy.txt"

# def show_tasks():
#     """ВиводитЬ усі справи з файлу. """
#     try:
#         with open(TODO_FILE, 'r', encoding='utf-8') as file:
#             tasks = file.readlines()
#     except FileNotFoundError:
#         print("⚠️Файл справ ще не існує. Справ немає!")
#         return
#     if not tasks:
#         print("🥳Список справ пустий! Ти вільний!")
#     else:
#         print("\n📃 ТВОЇ СПРАВИ HA сьогоднІ")
#         for i, task in enumerate(tasks,1):
#             print(f"{i}. {task.strip()}")
#         print("-" * 25)


# def add_task():
#     """Додає нову справу в кінець файлу (режим 'а'). """
#     new_task = input("Яку справу додати до списку? (Наприклад: Погуляти з собакою): ")
#     if new_task:
#         with open(TODO_FILE, 'a', encoding='utf-8') as file:
#             file.write(new_task + "\n")
#         print(f" ✅Справу '{new_task}' додано!")
#     else:
#         print("🛑Ти нічого не ввів. Справа не додана.")



# def clear_tasks():
#     """Очищає вміст файлу (записує пустий рядок, режим 'w')."""
#     if os.path.exists(TODO_FILE):
#         confirm = input("УВАГА! Ти справді хочеш ОЧИСТИТИ BCI СПРАВИ? (так/ні): ").lower()
#         if confirm == 'yes':
#             with open(TODO_FILE, 'w', encoding='utf-8') as file:
#                 file.write("")
#             print("Всі справи успішно видалено! (Файл очищено).")
#         else:
#             print("Очищення скасовано.")
#     else:
#         print("Файл справ не існує, нема чого очищати.")


# def todo_list_app():
#     """Головна функція програми Обліку Справ."""
#     print("\n* ПРОГРАМА ОБЛІКУ СПРАВ (TO-DO LIST)")
#     while True:
#         print("\n---Menue---")
#         print("1 - Показати всі справи")
#         print("2 - Додати нову справу")
#         print("3 - Очистити всі справи")
#         print("4 - Вийти з програми")

#         choice = input("Обери дію (1-4): ")

#         if choice == '1':
#             show_tasks()
#         elif choice == '2':
#             add_task()
#         elif choice == '3':
#             clear_tasks()
#         elif choice == '4':
#             print("Дякую за використання програми! До зустрічі.")
#             break
#         else:
#             print("Невірний вибір. Спробуй ще раз (1, 2, 3, або 4).")
     
# if  __name__=="__main__":

#     todo_list_app()


