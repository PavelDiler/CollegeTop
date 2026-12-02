days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]

try:
    number = int(input("Введите номер дня: "))

    if number < 1 or number > 7:
        raise IndexError

    print(days[number - 1])

except ValueError:
    print("Введите номер дня")

except IndexError:
    print("Нет такого дня")

finally:
    print("Проверка завершена")