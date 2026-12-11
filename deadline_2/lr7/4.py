call_counter: int = 0


def increment_counter() -> None:
    """увеличивает глобальный счётчик вызовов на 1."""
    global call_counter
    call_counter += 1


increment_counter()
increment_counter()
increment_counter()
print(call_counter)