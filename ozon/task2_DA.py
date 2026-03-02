"""
Дан вектор, надо удалить из него нули
"""

def sol(vec):
    return [x for x in vec if x != 0]

def sol(nums):
    if len(nums) < 2:
        return nums

    last_non_zero = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[last_non_zero] = nums[i]
            last_non_zero += 1

    for i in range(last_non_zero, len(nums)):
        nums[i] = 0
    return nums
