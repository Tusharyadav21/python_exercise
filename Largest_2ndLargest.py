largest = 0
second = 0
for i in range(10):
    n = int(input())
    if n > largest:
        second = largest
        largest = n
    elif n > second:
        second = n


print(largest, '\n', second)