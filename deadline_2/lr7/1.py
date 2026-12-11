def sum_numbers(*args: int | float) -> int | float:
    """вычисляет сумму произвольного количества числовых аргументов.

    Args:
        *args (int | float): числа для суммирования.

    Returns:
        int | float: сумма переданных чисел.
    """
    return sum(args)


print(sum_numbers(1, 2, 3, 4, 5))
