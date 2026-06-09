class Solution(object):
    def runningSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        result = []
        current_total = 0
        
        for num in nums:
         
            current_total = current_total + num

            result.append(current_total)
            
        return result