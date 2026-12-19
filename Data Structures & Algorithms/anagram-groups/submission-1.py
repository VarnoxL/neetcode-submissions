"""
Input: strs = ["act","pots","tops","cat","stop","hat"]

Output: [["hat"],["act", "cat"],["stop", "pots", "tops"]]

Goal: group the strs that are anagram together 

defaultdict: is a specialized dictionary that automatically creates default values for missing keys
tuple: tuple is an ordered, immutable (unchangeable) collection of items
Constraints: 
1 <= strs.length <= 10000.
0 <= strs[i].length <= 100
strs[i] is made up of lowercase English letters.

Brute force:
Sort each string and set them equal to each other

Optimized:
using a hashmap, we know there is a limit of 26 a-z

Time-space complexity:
0(m*n)
m = # of strs giving 
n = # of char per strs

"""


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = defaultdict(list)

        for i in strs:
            count = [0] * 26

            for c in i:
                count[ord(c) - ord("a")] += 1

            res[tuple(count)].append(i)
        
        return list(res.values())




        