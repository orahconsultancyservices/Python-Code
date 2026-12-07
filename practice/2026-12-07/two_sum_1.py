"""
Problem: Two Sum
Given nums = [7, 17, 16, 18, 5, -1, 19, -16, 10, -17, -7, -4] and target = -33,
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
    nums = [7, 17, 16, 18, 5, -1, 19, -16, 10, -17, -7, -4]
    target = -33
    print("Input:", nums, "Target:", target)
    print("Result indices:", two_sum(nums, target))
