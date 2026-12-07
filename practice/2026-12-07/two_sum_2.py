"""
Problem: Two Sum
Given nums = [-4, 1, -15, -14, -20, 2] and target = -3,
return the indices of the two numbers that add up to target.
"""

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return None


if __name__ == "__main__":
    nums = [-4, 1, -15, -14, -20, 2]
    target = -3
    print("Input:", nums, "Target:", target)
    print("Result indices:", two_sum(nums, target))
