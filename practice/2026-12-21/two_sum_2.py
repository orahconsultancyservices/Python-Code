"""
Problem: Two Sum
Given nums = [7, 14, -7, 19, -5, 5, 10, -13, 6, -16, 16, 0] and target = -1,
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
    nums = [7, 14, -7, 19, -5, 5, 10, -13, 6, -16, 16, 0]
    target = -1
    print("Input:", nums, "Target:", target)
    print("Result indices:", two_sum(nums, target))
