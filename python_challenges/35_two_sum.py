# Problem: Find two numbers that add up to a target value.
def two_sum(nums, target):
    seen = {}
    for i, value in enumerate(nums):
        diff = target - value
        if diff in seen:
            return [seen[diff], i]
        seen[value] = i
    return []
print(two_sum([2, 7, 11, 15], 9))
