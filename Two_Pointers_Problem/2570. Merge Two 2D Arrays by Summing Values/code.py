class Solution(object):
    def mergeArrays(self, nums1, nums2):
        """
        :type nums1: List[List[int]]
        :type nums2: List[List[int]]
        :rtype: List[List[int]]
        """
        a = []

        i = 0
        j = 0

        while i < len(nums1) and j < len(nums2):

            x = nums1[i][0]
            y = nums1[i][1]

            p = nums2[j][0]
            q = nums2[j][1]

            if x == p:
                a.append([x, y + q])
                i = i + 1
                j = j + 1

            elif x < p:
                a.append([x, y])
                i = i + 1

            else:
                a.append([p, q])
                j = j + 1

        while i < len(nums1):
            a.append(nums1[i])
            i = i + 1

        while j < len(nums2):
            a.append(nums2[j])
            j = j + 1

        return a