"""
anagrams: when two strs contains the same characters
eg: Input: s = "racecar", t = "carrace"
True

brute force:
going through both strs and creating a count for the characters, if thye have the same characters, return true otherwise false
Sort the array, check if it the same

Optimization:
Initially check the length of the string. If they're not the same then you can instantly know that they are not equal. 
Create a hashmap
Counter fucntion in python:
Counter(s) == Counter(t) 
most likely wont work in interview
sorted(s) == sorted(t) 
most likely wont work either

s, i     t, i
a  2      a  2
r  3      r
c         c
e         e

Time and space complexity:
0(s+t), 0(s+t)

"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        countS, countT = {}, {}

        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        for c in countS:
            if countS[c] != countT.get(c, 0):
                return False
        
        return True


        

        