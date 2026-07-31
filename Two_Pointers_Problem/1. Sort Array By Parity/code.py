class Solution(object):
    def sortArrayByParity(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        a = 0
        b = len(nums) - 1

        while a < b:

            if nums[a] % 2 != 0 and nums[b] % 2 == 0:
                temp = nums[a]
                nums[a] = nums[b]
                nums[b] = temp

                a = a + 1
                b = b - 1

            if a < b and nums[a] % 2 == 0:
                a = a + 1

            if a < b and nums[b] % 2 != 0:
                b = b - 1

        return nums