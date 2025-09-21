nums = [
    120,
    140,
    90,
    130,
    20,
    70,
]

minimum = 0
maximum = 0
p = 0

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if abs(nums[i] - nums[j]) > p:
            minimum = nums[j]
            maximum = nums[i]
            p = max(abs(nums[i] - nums[j]), p)

print("Maximum = ", maximum, "Minimum = ", minimum, "Max Profit  = ", p)
