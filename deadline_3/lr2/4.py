import time


def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start_time
        print(f"время выполнения функции {func.__name__}: {elapsed:.4f} сек")
        return result

    return wrapper


@timer
def slow_func():
    for _ in range(1000000):
        pass


slow_func()
