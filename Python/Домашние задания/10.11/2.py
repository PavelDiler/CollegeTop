try:
    num1 = int(input())
    num2 = int(input())
    print(num1 // num2)
except ValueError:
    print("Нужно ввести два целых числа")
except ZeroDivisionError:
    print("На ноль делить нельзя")