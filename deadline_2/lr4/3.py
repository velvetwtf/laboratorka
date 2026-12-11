tasks = []

while True:
    print("\nменю:")
    print("1 - показать все задачи")
    print("2 - добавить задачу")
    print("3 - отметить задачу как выполненную (удалить)")
    print("4 - выйти")
    
    choice = input("выберите действие: ")
    
    if choice == "1":
        if not tasks:
            print("список задач пуст")
        else:
            print("ваши задачи:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
                
    elif choice == "2":
        new_task = input("введите описание задачи: ")
        tasks.append(new_task)
        print("задача добавлена")
        
    elif choice == "3":
        if not tasks:
            print("удалять нечего, список задач пуст")
        else:
            print("ваши задачи:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            num = int(input("какую задачу выполнили? "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f'задача "{removed}" удалена')
            else:
                print("неверный номер задачи")
                
    elif choice == "4":
        break
    else:
        print("неверная команда")