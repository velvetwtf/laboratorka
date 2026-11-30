from random import randint

shop_name = input("Введите название вашего ларька: ")
print(f"=== CRM система Ларька «{shop_name}» ===")

counter = {
    "яблоки": {"max": 20, "current": 10},
    "бананы": {"max": 15, "current": 8},
    "арбузы": {"max": 10, "current": 5}
}

store = {
    "яблоки": {"max": 50, "current": 20},
    "бананы": {"max": 40, "current": 15},
    "арбузы": {"max": 30, "current": 10}
}

price = {
    "яблоки": {"sale_price": 50, "purchase price": 30},
    "бананы": {"sale_price": 70, "purchase price": 40},
    "арбузы": {"sale_price": 150, "purchase price": 90}
}

money = 1000

for day in range(1, 11):
    print(f"\n================ ДЕНЬ {day} из 10 ================")
    daily_earned = 0
    
    for fruit in price:
        price[fruit]["sale_price"] = max(10, price[fruit]["sale_price"] + randint(-10, 15))
        price[fruit]["purchase price"] = max(5, price[fruit]["purchase price"] + randint(-5, 10))
    
    while True:
        print(f"\nбаланс: {money} руб.")
        for f in counter:
            print(f"- {f}: на прилавке {counter[f]['current']}/{counter[f]['max']} | "
                  f"на складе {store[f]['current']}/{store[f]['max']} | "
                  f"продажа: {price[f]['sale_price']} р., закупка: {price[f]['purchase price']} р.")
        
        print("\nдействия:")
        print("1 - переложить товар со склада на прилавок")
        print("2 - закупить товар на склад")
        print("3 - закончить подготовку и открыть торговлю (завершить день)")
        
        action = input("выберите действие: ")
        
        if action == "1":
            fruit = input("название фрукта (Яблоки/Бананы/Арбузы): ").capitalize()
            if fruit in counter:
                amount = int(input("сколько переложить: "))
                space = counter[fruit]["max"] - counter[fruit]["current"]
                if amount <= store[fruit]["current"] and amount <= space and amount > 0:
                    store[fruit]["current"] -= amount
                    counter[fruit]["current"] += amount
                    print("товар выложен на прилавок.")
                else:
                    print("недостаточно товара на складе или нет места на прилавке.")
            else:
                print("такого фрукта нет.")
                
        elif action == "2":
            fruit = input("название фрукта (яблоки/бананы/арбузы): ").capitalize()
            if fruit in store:
                amount = int(input("сколько закупить: "))
                cost = amount * price[fruit]["purchase price"]
                space = store[fruit]["max"] - store[fruit]["current"]
                if amount <= space and cost <= money and amount > 0:
                    money -= cost
                    store[fruit]["current"] += amount
                    print(f"закуплено на {cost} руб.")
                else:
                    print("не хватает денег или места на складе.")
            else:
                print("такого фрукта нет.")
                
        elif action == "3":
            break
        else:
            print("Неизвестная команда.")

    # События дня: набег Ашота (шанс 20%)
    if randint(1, 100) <= 20:
        print("\n[!] ТРЕВОГА! подлый Ашот Похититель Арбузов взломал замок!")
        steal_percent = randint(50, 100) / 100
        for fruit in counter:
            stolen = int(counter[fruit]["current"] * steal_percent)
            counter[fruit]["current"] -= stolen
            if stolen > 0:
                print(f"ашот украл {stolen} шт. ({fruit}) с прилавка!")

    print("\nитоги торговли за день")
    for fruit in counter:
        if counter[fruit]["current"] > 0:
            sold = randint(0, counter[fruit]["current"])
            counter[fruit]["current"] -= sold
            earned = sold * price[fruit]["sale_price"]
            daily_earned += earned
            print(f"продано {fruit}: {sold} шт. (+{earned} руб.)")
        else:
            print(f"{fruit}: на прилавке пусто, продаж нет.")
            
    money += daily_earned
    print(f"заработано за день: {daily_earned} руб. итоговый баланс: {money} руб.")
    
    if money <= 0:
        print("\nу вас закончились деньги! бизнес закрыт, вы уезжаете на арбузные плантации.")
        break
else:
    print("\nПОБЕДА! вы продержались 10 дней! полиция вычислила ашота и посадила его на большой срок!")
