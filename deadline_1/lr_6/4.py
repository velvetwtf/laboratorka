text = input("введите произвольный текст: ")
start, end = map(int, input("введите два числа через пробел: ").split())
print(text[start - 1:end])