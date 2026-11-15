class Solution(object):
    def firstMissingPositive(self, nums):
        num_set = set(nums)
        i = 1
        
        # Keep checking the next number until we find one not in the set
        while i in num_set:
            i += 1
            
        return i