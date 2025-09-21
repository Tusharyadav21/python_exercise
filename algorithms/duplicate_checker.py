def hasDuplicates(nums) -> bool:
    l = 0

    while l in range(len(nums)):
        j = l + 1
        while j in range(len(nums)):
            if nums[l] == nums[j]:
                return True

            j += 1

        l += 1
    return False


hasDuplicates([1, 2, 3, 3])
