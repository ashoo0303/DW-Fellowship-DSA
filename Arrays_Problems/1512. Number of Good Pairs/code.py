class Solution(object):
    def numIdenticalPairs(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        seen_count = {}
      
        total_pairs = 0
        
        for num in nums:
          
            if num in seen_count:
               
                total_pairs += seen_count[num]
                
                seen_count[num] += 1
            else:
              
                seen_count[num] = 1
                
        return total_pairs