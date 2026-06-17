class Solution(object):
    def subsets(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        n = len(nums)
        result = []
        
    # Total subsets 2^n honge. 1 << n bilkul 2**n ki tarah kaam karta hai
    total_subsets = 1 << n

    # 0 se le kar (2^n - 1) tak loop chalayein
    for i in range(total_subsets):
        current_subset = []

        # Har binary number ke andar n bits ko check karein
        for j in range(n):
            # Agar 'i' ka 'j'th bit 1 hai, toh nums[j] ko subset mein daal dein
            if (i >> j) & 1:
                current_subset.append(nums[j])

        # Naya subset result mein add kar dein
        result.append(current_subset)

    return result