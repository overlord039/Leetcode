class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        for num in nums:
            arr=nums[:]
            arr.remove(num)
            if num not in arr:
                return num
    