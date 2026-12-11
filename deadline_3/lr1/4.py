def my_range(start, end, step):
    current = start
    if step > 0:
        while current < end:
            yield round(current, 10)
            current += step
    elif step < 0:
        while current > end:
            yield round(current, 10)
            current += step


for i in my_range(1, 3, 0.5):
    print(i)
