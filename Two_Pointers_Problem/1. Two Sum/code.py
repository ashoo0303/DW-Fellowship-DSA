class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        a = {}

        for i in range(len(nums)):
            x = target - nums[i]

            if x in a:
                return [a[x], i]

            a[nums[i]] = i