class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        c1 = 0
        c2 = 0
        p1 = None
        p2 = None
        n = len(nums)

        for i in nums:
            if i == p1:
                c1 += 1

            elif i == p2:
                c2 += 1

            elif c1 == 0:
                p1 = i
                c1 = 1

            elif c2 == 0:
                p2 = i
                c2 = 1

            else:
                c1 -= 1
                c2 -= 1

        ans = []

        if nums.count(p1) > n/3:
            ans.append(p1)

        if nums.count(p2) > n/3:
            ans.append(p2)

        return ans
        