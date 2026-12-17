import time


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def tail_fibonacci(n, accumulator=1, prev=0):
    if n == 0:
        return prev
    if n == 1:
        return accumulator
    return tail_fibonacci(n - 1, accumulator + prev, accumulator)


n = 35

start_time = time.time()
print(f"fibonacci({n}) = {fibonacci(n)}")
print(f"time taken (naive): {time.time() - start_time:.6f} seconds")

start_time = time.time()
print(f"tail fibonacci({n}) = {tail_fibonacci(n)}")
print(f"time taken (tail): {time.time() - start_time:.6f} seconds")