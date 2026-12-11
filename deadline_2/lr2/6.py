n = int(input("введите нечётное число n: "))
matrix = [[0] * n for _ in range(n)]

r = c = n // 2
num = 1
matrix[r][c] = num

directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
step_len = 1
dir_idx = 0

while num < n * n:
    for _ in range(2):
        dr, dc = directions[dir_idx % 4]
        for _ in range(step_len):
            if num >= n * n:
                break
            r += dr
            c += dc
            num += 1
            matrix[r][c] = num
        dir_idx += 1
    step_len += 1

width = len(str(n * n))
for row in matrix:
    print(" ".join(f"{val:>{width}}" for val in row))