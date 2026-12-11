import string

text = input("введите текст: ").lower()
clean_text = text.translate(str.maketrans("", "", string.punctuation))
unique_words = set(clean_text.split())

long_words = {word for word in unique_words if len(word) > 5}
has_keywords = "python" in unique_words or "programming" in unique_words

print(f"\nуникальные слова: {len(unique_words)}")
print(f"длинные слова: {long_words}")
print(f"найдены ключевые слова: {has_keywords}")
