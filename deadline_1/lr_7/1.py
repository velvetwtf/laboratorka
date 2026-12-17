direction = input("введите направление (left, right, straight, back): ").strip().lower()

match direction:
    case "left":
        print("иду влево")
    case "right":
        print("иду вправо")
    case "straight":
        print("иду прямо")
    case "back":
        print("иду назад")
    case _:
        print("неправильное направление")