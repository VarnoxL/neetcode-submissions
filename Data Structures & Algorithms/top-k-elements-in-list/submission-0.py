"""
eg: Input: nums = [1,2,2,3,3,3], k = 2
Output: [2,3]

return the two most common element

brute force:
look at every value within the nums array, and initialize a count

Optimization:
max heap, using bucket sort to solve, the value isnt bounded so cannot use regular bucket sort
instead you should use another type of bucket sort, the index will actually be count and value will be a list of the value that 
have that perticaular count, check the amount of the value within the index to find total amount of possible 

eg. 1, 1, 1, 2, 2, 100
0  1    2   3  4  5  6
 [100] [2] [1]


time and space complexity 
0(n) 
"""



class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #use hashmap to count 
        count = {}
        #array, size of our input
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():
            freq[c].append(n)

        res = []
        for i in range(len(freq) -1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res

