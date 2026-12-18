"""
nums[i] + nums[j] == target
enumerate, return both value and index
eg:
10 - 4 = 6
brute force:
adding each value = target, keeping looping through the arrary 
eg. nums = [3,4,5,6], target = 7
3 + 4 = 7
3 + 5 = 8
"""


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in seen:
                return [seen[diff], i]
            #update hashmap
            seen[n] = i
         
        