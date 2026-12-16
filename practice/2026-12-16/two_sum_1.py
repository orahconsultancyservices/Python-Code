"""
Problem: Two Sum
Given nums = [3, -6, 2, -1, 0, -17, 14, 13] and target = 2,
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
    nums = [3, -6, 2, -1, 0, -17, 14, 13]
    target = 2
    print("Input:", nums, "Target:", target)
    print("Result indices:", two_sum(nums, target))
