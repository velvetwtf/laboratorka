import random
import string

def generate_random_string(length: int) -> str:
    """генерирует случайную строку из букв ascii и цифр"""
    characters = string.ascii_letters + string.digits + string.punctuation + ' '
    random_string = ' '.join(random.choice(characters) for i in range(length))
    return random_string

message = input("введите сообщение: ")
n = int(input("введите количество подстановочных символов т: "))

encoded_message = ""
for char in message:
    encoded_message += char + generate_random_string(n)

print("кодированное послание:", encoded_message)