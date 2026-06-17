class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result = []
        
    # Helper function jo hamari permutation banayega
    def backtrack(current_permutation):
        # Base Case: Agar permutation ki length array ki length ke barabar ho gayi,
        # iska matlab saare numbers use ho gaye hain!
        if len(current_permutation) == len(nums):
            result.append(list(current_permutation))
            return

        # Har number ko try karein
        for num in nums:
            # Agar yeh number pehle se hamari current tarteeb mein mojood hai, toh skip karein
            if num in current_permutation:
                continue

            # Choice: Number ko permutation mein shamil karein
            current_permutation.append(num)

            # Recursion: Agle qadam (level) par jayein taake baqi bache hue numbers add hon
            backtrack(current_permutation)

            # Backtrack: Aakhri number ko nikal dein taake koi doosri tarteeb ban sakay
            current_permutation.pop()

    # Shuruwaati call ek khali list ke sath
    backtrack([])

    return result