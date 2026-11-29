symbol = input("символ: ")
height = int(input("высота: "))
width = int(input("ширина: "))

row = 0
while row < height:
    col = 0
    while col < width:
        print(symbol, end="")
        col += 1
    print()
    row += 1
