class Solution(object):
    def containsDuplicate(self, nums):
       # return len(nums)!=len(set(nums))
    
        if len(set(nums))!=len(nums):
            return True
        else:
            return False    

        