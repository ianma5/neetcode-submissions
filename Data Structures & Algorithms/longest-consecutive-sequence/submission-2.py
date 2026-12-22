class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums)

        longest = 0

        for num in hashset:
            if num-1 not in hashset: # start of sequence
                test = num
                sequence = 1
                while test+1 in hashset:
                    test+=1
                    sequence +=1
                if sequence > longest:
                    longest = sequence
        return longest