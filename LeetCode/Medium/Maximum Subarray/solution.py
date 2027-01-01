class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        gmax = nums[0]
        cmax = 0
        for i in nums:
            if cmax > 0:
                cmax += i      # pichla sum faydemand hai, extend karo
            else:
                cmax = i       # naya subarray yahin se shuru
            if cmax > gmax:
                gmax = cmax
        return gmax