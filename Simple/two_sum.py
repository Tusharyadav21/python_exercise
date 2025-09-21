# Given an array of integers, return indices of the two numbers that add up to a target.


def two_sum(array: list, target: int) -> bool:
    l = 0

    while l < len(array) - 1:
        r = l + 1
        while r < (len(array)):
            if array[l] + array[r] == target:
                print(array[l], array[r])
                return True
            r += 1

        l += 1

    return False


arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
k = 12
print(two_sum(arr, k))
