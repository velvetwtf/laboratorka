def simple_calculator(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            return "ошибка: деление на ноль"
        return a / b
    else:
        return "неизвестный оператор"

result = simple_calculator(10, 5, '*')
print(result)