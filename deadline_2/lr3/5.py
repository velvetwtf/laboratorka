import string

word_stats = {}
print("введите текст (пустая строка для завершения):")

while True:
    line = input()
    if line == "":
        break
    
    clean_line = line.lower().translate(str.maketrans("", "", string.punctuation))
    for word in clean_line.split():
        word_stats[word] = word_stats.get(word, 0) + 1

print(f"статистика слов: {word_stats}")
