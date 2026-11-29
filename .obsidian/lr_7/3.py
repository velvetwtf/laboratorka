text = input("введите произвольный текст: ")
word = input("введите слово: ")

if word in text:
    print(f"слово '{word}' есть в тексте. встречается раз: {text.count(word)}")
else:
    print(f"слова '{word}' нет в тексте.")
