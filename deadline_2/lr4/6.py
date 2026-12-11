import random

field = [[' ', ' ', ' '],
         [' ', ' ', ' '],
         [' ', ' ', ' ']]

def print_board():
    print("\n   0  1  2")
    for i in range(3):
        row_display = [cell if cell != ' ' else '_' for cell in field[i]]
        print(f"{i}  {'  '.join(row_display)}")
    print()

def check_win(player):
    for i in range(3):
        if all(field[i][j] == player for j in range(3)):
            return True
        if all(field[j][i] == player for j in range(3)):
            return True
    if all(field[i][i] == player for i in range(3)):
        return True
    if all(field[i][2 - i] == player for i in range(3)):
        return True
    return False

def is_draw():
    return all(cell != ' ' for row in field for cell in row)

mode = input("выберите режим (1 - два игрока, 2 - против компьютера): ")
current_player = 'X'

while True:
    print_board()
    
    if mode == "2" and current_player == 'O':
        free_cells = [(r, c) for r in range(3) for c in range(3) if field[r][c] == ' ']
        row, col = random.choice(free_cells)
        print(f"ход компьютера (O): {row},{col}")
    else:
        move = input(f"ход игрока {current_player}: ")
        try:
            row, col = map(int, move.replace(" ", ",").split(","))
            if not (0 <= row <= 2 and 0 <= col <= 2):
                print("координаты должны быть от 0 до 2")
                continue
            if field[row][col] != ' ':
                print("эта клетка уже занята")
                continue
        except ValueError:
            print("введите две цифры через запятую или пробел (например: 1,1)")
            continue

    field[row][col] = current_player

    if check_win(current_player):
        print_board()
        print(f"победил игрок {current_player}")
        break

    if is_draw():
        print_board()
        print("ничья")
        break

    current_player = 'O' if current_player == 'X' else 'X'
