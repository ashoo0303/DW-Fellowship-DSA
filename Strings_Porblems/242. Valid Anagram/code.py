class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        if len(s) != len(t):
            return False
            
        letter_counts = {}

        for char in s:
            if char in letter_counts:
                letter_counts[char] += 1
            else:
                letter_counts[char] = 1
                
        for char in t:

            if char not in letter_counts or letter_counts[char] == 0:
                return False
                
            letter_counts[char] -= 1
            
        return True