# скрипт для подсчета слов или строк в файле
# автор: Новолодсая С.С

import sys

def read_file(file_name):
    try:
        f = open(file_name, "r", encoding="utf-8")  # открываем файл на чтение
        content = f.read()  # читаем весь файл в переменную
        f.close()  # закрываем файл
        return content
    except FileNotFoundError:
        # если файл не найден
        print("Ошибка: файл не найден :(")
        return None
    except Exception as e:
        print("Произошла ошибка:", e)
        return None


def count_words(text):
    # считаем слова
    words = text.split()
    return len(words)


def count_lines(text):
    # считаем строки
    lines = text.split("\n")  # разбиваем по переносам строк
    return len(lines)


def main():
    print("Программа для подсчета слов и строк")
    # проверяем передали ли нам имя файла
    if len(sys.argv) < 2:
        # если не передали, спрашиваем у пользователя
        file_name = input("Введите имя файла: ")
    else:
        file_name = sys.argv[1]  # берем из аргументов

    text_from_file = read_file(file_name)

    if text_from_file is None:
        # если файл не прочитался, завершаем программу
        print("Не удалось открыть файл, программа завершена")
        return  # выходим из функции

    print("Что нужно посчитать?")
    print("1 - количество слов")
    print("2 - количество строк")
    choice = input("Ваш выбор (1 или 2): ")

    if choice == "1":
        result = count_words(text_from_file)
        print("Количество слов в файле:", result)
    elif choice == "2":
        result = count_lines(text_from_file)
        print("Количество строк в файле:", result)
    else:
        print("Вы ввели неправильное число!!")


if __name__ == "__main__":
    main()