def deep_flatten(lst):
    if not lst:
        return []
    first, rest = lst[0], lst[1:]
    if isinstance(first, list):
        return deep_flatten(first) + deep_flatten(rest)
    return [first] + deep_flatten(rest)


complex_lst = [1, [2, list((3, 4)), 5], 6, [list((7,)), 8]]
print(deep_flatten(complex_lst))