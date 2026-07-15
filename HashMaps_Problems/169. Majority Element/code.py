class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        a = None
        b = 0

        for i in range(len(nums)):

            if b == 0:
                a = nums[i]

            if nums[i] == a:
                b = b + 1
            else:
                b = b - 1

        return a