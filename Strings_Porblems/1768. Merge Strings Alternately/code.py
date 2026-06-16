class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """
        result = []
        i = 0
        
        # Step 1: Jab tak dono strings mein characters mojood hain, ek ek karke uthayein
        while i < len(word1) and i < len(word2):
            result.append(word1[i])
            result.append(word2[i])
            i += 1
            
        # Step 2: Agar word1 lamba tha aur uske characters bach gaye hain
        if i < len(word1):
            result.append(word1[i:]) # Baqi saara hissa aakhir mein jor dein
            
        # Step 3: Agar word2 lamba tha aur uske characters bach gaye hain
        if i < len(word2):
            result.append(word2[i:])
            
        # Step 4: List ko aapas mein jor kar final string bana dein
        return "".join(result)
        