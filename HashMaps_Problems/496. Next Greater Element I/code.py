class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        greater_map = {}
        stack = []
        
        for num in nums2:
           
            while stack and num > stack[-1]:
                
                popped_num = stack.pop()
                greater_map[popped_num] = num
            
         
            stack.append(num)
            
   
        result = []
        for num in nums1:
        
            if num in greater_map:
                result.append(greater_map[num])
            else:
                result.append(-1)
                
        return result