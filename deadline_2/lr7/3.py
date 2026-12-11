def calc_avg(numbers: list[int | float]) -> float:
    """вычисляет среднее арифметическое элементов списка.

    Args:
        numbers (list[int | float]): список чисел.

    Returns:
        float: среднее значение или 0.0, если список пуст.
    """
    if not numbers:
        return 0.0

    return sum(numbers) / len(numbers)


def fmt_fio(parts: list[str], capitalize: bool = True) -> str:
    """объединяет части фио в единую строку с опциональным форматированием регистра.

    Args:
        parts (list[str]): список строк с частями фио.
        capitalize (bool): делать ли первые буквы слов заглавными.

    Returns:
        str: отформатированная строка фио.
    """
    fio = " ".join(parts)

    if capitalize:
        return fio.title()

    return fio


def filter_scores(data_dict: dict[str, int | float], min_value: int | float) -> dict[str, int | float]:
    """фильтрует словарь оценок, оставляя значения не ниже заданного порога.

    Args:
        data_dict (dict[str, int | float]): словарь с предметами и баллами.
        min_value (int | float): минимальный проходной балл.

    Returns:
        dict[str, int | float]: отфильтрованный словарь оценок.
    """
    result = {}

    for key, value in data_dict.items():
        if value >= min_value:
            result[key] = value

    return result


print(calc_avg([10, 20, 30, 40]))

print(fmt_fio(["петров", "иван", "сергеевич"]))
print(fmt_fio(["сидорова", "анна", "валерьевна"], capitalize=False))

scores = {"math": 95, "history": 78, "english": 88, "art": 92}
print(filter_scores(scores, 90))