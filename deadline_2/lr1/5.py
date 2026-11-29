text = input("ввведите строку: ")
vowels = "аеёиоуыэюяaeiouyАЕЁИОУЫЭЮЯAEIOUY"
result = ""
i = 0

while i < len(text):
    if text[i] not in vowels:
        result += text[i]
    i += 1

print(result)