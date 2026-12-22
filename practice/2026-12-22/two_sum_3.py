"""
Problem: Two Sum
Given nums = [13, -1, 5, 19, 17, 14, 6, -14, -16, -8, -3, -20] and target = 5,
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
    nums = [13, -1, 5, 19, 17, 14, 6, -14, -16, -8, -3, -20]
    target = 5
    print("Input:", nums, "Target:", target)
    print("Result indices:", two_sum(nums, target))
