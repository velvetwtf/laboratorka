phone_book = {
    "иван": "+79991112233",
    "мария": "+79994445566",
    "алексей": "+79997778899"
}

while True:
    print("\nвыберите действие:")
    print("1 - показать все контакты")
    print("2 - добавить контакт")
    print("3 - удалить контакт")
    print("4 - выйти")
    
    choice = input("ваш выбор: ")
    
    if choice == "1":
        for name, phone in phone_book.items():
            print(f"{name}: {phone}")
            
    elif choice == "2":
        name = input("введите имя: ")
        if name in phone_book:
            print("контакт с подобным именем уже есть.")
        else:
            phone = input("введите номер телефона: ")
            phone_book[name] = phone
            print("контакт добавлен.")
            
    elif choice == "3":
        name = input("введите имя для удаления: ")
        if name in phone_book:
            del phone_book[name]
            print("контакт удалён.")
        else:
            print("такого контакта не существует.")
            
    elif choice == "4":
        exit()
    else:
        print("неверный ввод, выберите от 1 до 4.")
