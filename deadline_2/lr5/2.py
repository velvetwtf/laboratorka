students = [
    ("Анна", 21, 4.5),
    ("Петр", 22, 4.2),
    ("Мария", 19, 4.8),
    ("Иван", 20, 3.9),
    ("Елена", 23, 4.6)
]

print("студенты старше 20 лет:")
for name, age, score in students:
    if age > 20:
        print(f"- {name} ({age}), средний балл: {score}")

best_student = max(students, key=lambda s: s[2])
print(f"\nлучший студент: {best_student[0]}, средний балл: {best_student[2]}")

sorted_students = sorted(students, key=lambda s: s[0])
print("\nсортировка по имени:")
for student in sorted_students:
    print(student)
