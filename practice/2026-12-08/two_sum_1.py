"""
Problem: Two Sum
Given nums = [14, 5, -9, -18, 17, 3, 7, -15] and target = 20,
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
    nums = [14, 5, -9, -18, 17, 3, 7, -15]
    target = 20
    print("Input:", nums, "Target:", target)
    print("Result indices:", two_sum(nums, target))
