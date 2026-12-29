"""
Problem: Two Sum
Given nums = [16, 19, -15, -13, 7, -16, -1, 4, -17, 15, -11, -7] and target = -33,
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
    nums = [16, 19, -15, -13, 7, -16, -1, 4, -17, 15, -11, -7]
    target = -33
    print("Input:", nums, "Target:", target)
    print("Result indices:", two_sum(nums, target))
