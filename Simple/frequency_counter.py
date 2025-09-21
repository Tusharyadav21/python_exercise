# Find the element that occurs most frequently in a list.


def frequency_counter(arr: list) -> int:
    count = {}

    for num in arr:
        count[num] = 1 + count.get(num, 0)

    num = 0
    value = 0
    for n, c in count.items():
        if num < c:
            num = c
            value = n

    return [value, num]


arr = [1, 2, 3, 4, 4, 4, 2, 2, 1, 4, 3, 5, 6, 7, 9, 1, 2, 3, 4, 4, 5, 6, 7]

print(frequency_counter(arr))
