import math

num1_str, op, num2_str = input("Введите через пробел число 1, знак и число 2: ").split()
num1 = float(num1_str)
num2 = float(num2_str)

match op:
    case "+":
        print(num1 + num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1 * num2)
    case "/":
        print(num1 / num2 if num2 != 0 else "ошибка: деление на ноль")
    case "%":
        print(num1 % num2 if num2 != 0 else "ошибка: деление на ноль")
    case "//":
        print(num1 // num2 if num2 != 0 else "ошибка: деление на ноль")
    case "**":
        print(num1 ** num2)
    case "%%":
        print((num1 * num2) / 100)
    case "/**":
        print(math.sqrt(num1) if num1 >= 0 else "ошибка: корень из отрицательного числа")
    case _:
        print("неизвестный оператор")