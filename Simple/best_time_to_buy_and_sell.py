def best_time_to_buy_and_sell(arr: list) -> list:
    l = 0
    maxP = 0
    result = []
    while l < len(arr):
        r = l + 1
        while r < len(arr):
            if maxP < arr[r] - arr[l]:
                maxP = arr[r] - arr[l]
                result = [l, r]

            r += 1
        l += 1

    return [maxP, result]


array = [7, 6, 5, 4, 3, 2, 1, 1, 2, 34, 5, 6, 7, 8]
print(best_time_to_buy_and_sell(array))
