class Solution(object):
    def rotate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k % n

        def rev(a, b):
            while a < b:
                temp = nums[a]
                nums[a] = nums[b]
                nums[b] = temp

                a = a + 1
                b = b - 1

        rev(0, n - 1)
        rev(0, k - 1)
        rev(k, n - 1)