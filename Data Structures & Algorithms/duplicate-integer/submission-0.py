"""
constraints: 
0 <= nums.length <= 10^5
-10^9 <= nums[i] <= 10^9

brute force approach:
check every int in array nums and see if it exist

create a set(), because no duplicate are allowed
you can also sort the input, you can just check the int right next to each other so only one iteration 

Time complexity: 0(n) 
Space complexity: 0(n)
"""



class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        Seen = set()

        for i in nums:
            if i in Seen:
                return True
            Seen.add(i)
        return False


        



        
        
    

        