from random import randint

random_num = randint(1, 100)
guess = int(input("угадайте число от 1 до 100: "))

while guess != random_num:
    if guess < random_num:
        print("больше")
    else:
        print("меньше")
    guess = int(input("попробуйте ещё раз: "))

print("угадал!")