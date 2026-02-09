def search(nums, target):
    l = 0
    r = len(nums) - 1

    while l <= r:
        m = l + (r - l) // 2

        if target == nums[m]:
            return m
        elif target > nums[m]:
            l = m + 1
        else:
            r = m - 1

    return -1


search(nums=[-1, 0, 2, 4, 6, 8], target=-1)
