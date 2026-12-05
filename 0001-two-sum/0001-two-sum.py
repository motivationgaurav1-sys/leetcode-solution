class Solution(object):
    def twoSum(self, nums, target):
        seen={}
        for a in range(len(nums)):
            num=nums[a]
            need=target-num
            if need in seen:
                return [seen[need],a]
            seen[num]=a    
            
        
        
         
        