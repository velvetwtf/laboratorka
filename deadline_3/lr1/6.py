def flat_gen(nested_list):
    for sublist in nested_list:
        yield from sublist


flat_generator = flat_gen

matrix = [
    list((1, 2, 3)),
    list((4, 5)),
    [6, 7, 8, 9]
]

for num in flat_generator(matrix):
    print(num, end=" ")
