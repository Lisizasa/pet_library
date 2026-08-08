from cli import *


def main():
    make_db()
    while True:
        show_menu()
        ans = input("> Ваш выбор: ")
        if ans == "1":
            show_books(get_books())
        elif ans == "2":
            add_new_book()
        elif ans == "3":
            author = input("> Введите автора: ")
            show_books(get_books({"author": author}))
        elif ans == "4":
            genre = input("Введите автора: ")
            show_books(get_books({"genre": genre}))
        elif ans == "5":
            show_books(get_books())
            book_to_mark = input("> Введите ID книги: ")
            mark_as_read(book_to_mark)
        elif ans == "6":
            show_books(get_books())
            book_to_delete = input("> Введите ID книги для удаления: ")
            del_ans = input("> Точно удалить? Введите Y, если Да или любой другой символ, если Нет: ")
            if del_ans == "Y":
                delete_book(book_to_delete)
                print()
        elif ans == "7":
            manage_genres()
        elif ans == "0":
            break
        else:
            print("Требуется ввести число от 0 до 7.\n")



def make_db():
    try:
        init_database()
    except Exception as e:
        print(f"Ошибка подключения к БД: {e}")
        print("Проверьте настройки в файле .env\n\n")
        return


if __name__ == "__main__":
    main()