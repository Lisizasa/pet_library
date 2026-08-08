from db import add_genre, get_all_genres, delete_genre, add_book, get_books, mark_as_read, delete_book, init_database

def show_menu():
    print("Выберите действие:")
    print("1. Показать все книги")
    print("2. Добавить книгу")
    print("3. Найти по автору")
    print("4. Найти по жанру")
    print("5. Отметить прочитанной")
    print("6. Удалить книгу")
    print("7. Управление жанрами")
    print("0. Выход\n\n")


def add_new_book():
    title = input("Введите название: ")
    author = input("Введите автора: ")
    year = int(input("Введите год: "))
    genre = input("Введите жанр (оставьте пустым, если нет): ") or None
    add_book(title, author, year, genre)
    print("Книга добавлена!\n\n")


def show_books(books=None):
    if not books:
        print("Библиотека пуста.\n\n")
        return
    for i in books:
        is_read = "Прочитана" if i["is_read"] else "Не прочитана"
        genre = i.get("genre_name") or "Без жанра"
        print(f"ID: {i["id"]}")
        print(f"Название: {i["name"]}")
        print(f"Автор: {i["author"]}")
        print(f"Год выпуска: {i["year"]}")
        print(f"Жанр: {genre}")
        print(f"Статус: {is_read}\n")


def manage_genres():
    while True:
        print("Выберите действие:")
        print("1. Показать жанры")
        print("2. Добавить новый жанр")
        print("3. Удалить жанр")
        print("4. Выйти в главное меню\n\n")

        ans = input("> ")
        if ans == "1":
            for i in get_all_genres():
                print(f"{i['id']}. {i['name']}")
            print("\n\n")
        elif ans == "2":
            genre_name = input("> Введите название жанра: ")
            add_genre(genre_name)
            print("\n\n")
        elif ans == "3":
            for i in get_all_genres():
                print(f"ID:{i['id']}. Название: {i['name']}")
            del_genre = input("\n> Выберите жанр для удаления (введите его ID): ")
            delete_genre(del_genre)
            print("\n\n")
        elif ans == "4":
            break
        else:
            print("> Введите число от 1 до 4 для взаимодействия с меню.")

