fruits = {
    "яблоки": 5,
    "бананы": 3,
    "апельсины": 10,
    "арбузы": 33
}

for fruit, count in fruits.items():
    print(f"за прилавком есть {count} {fruit}")

# Продали 2 яблока
fruits["яблоки"] -= 2

# Ашот украл все арбузы
fruits["арбузы"] = 0

print("-" * 30)
for fruit, count in fruits.items():
    print(f"за прилавком осталось {count} {fruit}")
