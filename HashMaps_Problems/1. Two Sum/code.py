class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
     
        seen_numbers = {}
        
      
        for index, num in enumerate(nums):
           
            complement = target - num
            
            if complement in seen_numbers:
               
                return [seen_numbers[complement], index]
                
          
            seen_numbers[num] = index