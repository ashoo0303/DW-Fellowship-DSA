class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        
        jewel_set = set(jewels)
        
        jewel_count = 0

        for stone in stones:

            if stone in jewel_set:
                jewel_count += 1

        return jewel_count