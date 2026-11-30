import string
from collections import Counter

print("введите текст (для завершения нажмите enter на пустой строке):")
lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

full_text = " ".join(lines).lower()
clean_text = full_text.translate(str.maketrans("", "", string.punctuation))
words = clean_text.split()

if words:
    longest_word = max(words, key=len)
    shortest_word = min(words, key=len)
    avg_length = sum(len(w) for w in words) / len(words)
    top_5 = Counter(words).most_common(5)

    print(f"самое длинное слово: {longest_word}")
    print(f"самое короткое слово: {shortest_word}")
    print(f"средняя длина: {avg_length:.1f}")
    print(f"топ-5 слов: {top_5}")
else:
    print("текст не содержит слов")
