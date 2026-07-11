class Solution(object):
    def checkIfPangram(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
    
        unique_letters = set(sentence)
        
        return len(unique_letters) == 26