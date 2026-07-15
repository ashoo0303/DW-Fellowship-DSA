class Solution(object):
    def threeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        a = []

        nums.sort()
        n = len(nums)

        for i in range(n - 2):

            if nums[i] > 0:
                break

            if i > 0 and nums[i] == nums[i - 1]:
                continue

            b = i + 1
            c = n - 1

            while b < c:

                x = nums[i] + nums[b] + nums[c]

                if x == 0:

                    a.append([nums[i], nums[b], nums[c]])

                    while b < c and nums[b] == nums[b + 1]:
                        b = b + 1

                    while b < c and nums[c] == nums[c - 1]:
                        c = c - 1

                    b = b + 1
                    c = c - 1

                elif x < 0:
                    b = b + 1

                else:
                    c = c - 1

        return a