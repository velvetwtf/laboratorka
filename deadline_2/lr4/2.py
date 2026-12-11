numbers = [14, 53, 88, 7, 42, 61, 95, 20, 39, 74]

even_numbers = [num for num in numbers if num % 2 == 0]
greater_than_50 = [num for num in numbers if num > 50]

print(f"исходный список: {numbers}")
print(f"чётные числа: {even_numbers}")
print(f"числа больше 50: {greater_than_50}")
