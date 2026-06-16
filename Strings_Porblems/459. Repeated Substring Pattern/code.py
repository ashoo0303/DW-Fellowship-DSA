class Solution(object):
    def repeatedSubstringPattern(self, s):
        """
        :type s: str
        :rtype: bool
        """
    
        doubled_s = s + s
        
        modified_s = doubled_s[1:-1]
        
        return s in modified_s