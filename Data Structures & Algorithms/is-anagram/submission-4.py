class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # anagrams: same number of characters
        # hashmap where character maps to its total count
        # compare hashmaps?
        hm1 = {}
        hm2 = {}


        for c in s:
            if c in hm1:
                hm1[c] += 1
            else:
                hm1[c] = 1
        for c in t:
            if c in hm2:
                hm2[c] += 1
            else:
                hm2[c] = 1
        
        if hm1 == hm2:
            return True
        return False