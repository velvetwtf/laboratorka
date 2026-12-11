math_students = {"Alice", "Bob", "Charlie", "David"}
physics_students = {"Bob", "David", "Eve", "Frank"}
cs_students = {"Alice", "Charlie", "Eve", "Grace"}

all_three = math_students & physics_students & cs_students

only_one = (
    (math_students - physics_students - cs_students) |
    (physics_students - math_students - cs_students) |
    (cs_students - math_students - physics_students)
)

math_not_physics = math_students - physics_students
total_unique = len(math_students | physics_students | cs_students)

print(f"все три курса: {all_three}")
print(f"только один курс: {only_one}")
print(f"математика но не физика: {math_not_physics}")
print(f"всего студентов: {total_unique}")