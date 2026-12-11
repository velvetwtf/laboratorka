def find_common_elements(list1: list, list2: list) -> list:
    """находит общие уникальные элементы двух списков.

    Args:
        list1 (list): первый список элементов.
        list2 (list): второй список элементов.

    Returns:
        list: новый список общих элементов без дубликатов.
    """
    return list(set(list1) & set(list2))


list1 = [1, 2, 3, 4, 5, 5]
list2 = [4, 5, 6, 7, 8, 5]
common = find_common_elements(list1, list2)
print(common)