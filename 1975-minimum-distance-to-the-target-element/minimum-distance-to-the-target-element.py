class Solution(object):
    def getMinDistance(self, nums, target, start):
        """
        :type nums: List[int]
        :type target: int
        :type start: int
        :rtype: int
        """
        for i in range(len(nums)):
            if start - i >= 0 and nums[start - i] == target:
                return i
            if start + i < len(nums) and nums[start + i] == target:
                return i
                
        return -1
        