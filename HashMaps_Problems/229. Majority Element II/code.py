class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        if len(nums) == 0:
            return []

        a = None
        b = None

        x = 0
        y = 0

        for i in range(len(nums)):

            if nums[i] == a:
                x = x + 1

            elif nums[i] == b:
                y = y + 1

            elif x == 0:
                a = nums[i]
                x = 1

            elif y == 0:
                b = nums[i]
                y = 1

            else:
                x = x - 1
                y = y - 1

        c = []
        n = len(nums)

        if nums.count(a) > n // 3:
            c.append(a)

        if b != a and nums.count(b) > n // 3:
            c.append(b)

        return c