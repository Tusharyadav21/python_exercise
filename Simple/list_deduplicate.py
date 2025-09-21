nums = [1, 1, 1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1]

arr = []
for i in nums:
    if i not in arr:
        arr.append(i)

print(arr)


print(list(set(nums)))
