count = int(input("сколько чисел вы хотите ввести? "))
numbers = []

for i in range(1, count + 1):
    num = float(input(f"Введите число {i}: "))
    numbers.append(num)

avg = sum(numbers) / count
above_avg = 0

for num in numbers:
    if num > avg:
        above_avg += 1

print("\nрезультаты:")
print(f"максимальное: {max(numbers):g}")
print(f"минимальное: {min(numbers):g}")
print(f"среднее: {avg}")
print(f"чисел больше среднего: {above_avg}")