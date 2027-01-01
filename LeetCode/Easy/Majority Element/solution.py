class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        c=1
        n = len(nums)
        p = nums[0]
        for i in range(1,n):
            if nums[i] == p:
                c += 1
            else:
                c -= 1
            if c == 0:
                p = nums[i]
                c = 1
        return p