class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}

        for string in strs:
            aarray = [0] * 26
            for c in string:
                aarray[ord(c) - 97] += 1
            array = tuple(aarray)
            if array not in hashmap:
                hashmap[array] = [string]
            else:
                hashmap[array].append(string)
        
        final_array = []
        for item in hashmap:
            final_array.append(hashmap[item])
        
        return final_array