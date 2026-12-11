def squares_gen(n):
    for i in range(1, n + 1):
        yield i ** 2


squares_generator = squares_gen

gen = squares_generator(4)
for val in gen:
    print(val)
