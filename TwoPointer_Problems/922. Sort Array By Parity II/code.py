class Solution(object):
    def sortArrayByParityII(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        a = 0
        b = 1
        n = len(nums)

        while a < n:

            if nums[a] % 2 == 0:
                a = a + 2

            else:

                while nums[b] % 2 != 0:
                    b = b + 2

                temp = nums[a]
                nums[a] = nums[b]
                nums[b] = temp

                a = a + 2
                b = b + 2

        return nums