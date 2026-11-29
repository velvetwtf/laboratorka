text = input("введите произвольный текст: ")
str1, str2 = input("введите строку1 и строку2 через пробел: ").split()
result = text.replace(str1, str2)
print(result)