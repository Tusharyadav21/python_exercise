def top_k_frequent():
    nums = [1, 5, 6, 2, 2, 3, 2, 3, 2, 3, 3, 3]
    k = 2
    count = {}  # store frequency of each number
    freq = [[] for i in range(len(nums) - 1)]  # buckets where index = frequency

    # count the frequency of each element
    for n in nums:
        count[n] = 1 + count.get(n, 0)

    # place numbers into their frequency bucket
    for n, c in count.items():
        freq[c].append(n)

    res = []  # final top k frequent numbers
    # iterate from highest freq to lowest
    for i in range(len(freq) - 1, 0, -1):
        for n in freq[i]:
            res.append(n)
            if len(res) == k:  # stop once k elements collected
                print("RESULT : ", res)

    print(count)  # frequency map
    print(freq)  # bucket list
    print(res)  # final result list


# call the function
top_k_frequent()
