password = input("придумайте пароль: ")
confirm = input("подтвердите пароль: ")

if password != confirm:
    print("пароли не совпадают!")
else:
    login_pass = input("введите пароль для авторизации: ")
    if login_pass == password:
        print("Access")
    else:
        print("Denied")