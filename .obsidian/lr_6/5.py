text = input("введите произвольный текст: ")
word = input("введите слово для поиска: ")

count = text.count(word)
first_index = text.find(word)
cleaned_text = text.replace(word, "")

print(f"количество встреченных слов: {count}")
print(f"индекс первого встреченного слова: {first_index}")
print(f"строка без слова: {cleaned_text}")