"""
Problem: Two Sum
Given nums = [2, -17, 9, -19, 13, 19] and target = 21,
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
    nums = [2, -17, 9, -19, 13, 19]
    target = 21
    print("Input:", nums, "Target:", target)
    print("Result indices:", two_sum(nums, target))
