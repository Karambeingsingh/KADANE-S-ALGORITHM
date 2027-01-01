class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        cmax = cmin = gmax = nums[0]

        for i in range(1, len(nums)):
            x = nums[i]
            temp1 = x * cmax
            temp2 = x * cmin

            cmax = max(x, temp1, temp2)
            cmin = min(x, temp1, temp2)

            gmax = max(gmax, cmax)

        return gmax
        