class Solution(object):
    def minDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if len(nums) <= 4:
            return(0)

        else:
            nums.sort()

            answer = float('inf')

            for i in range(4):
                difference = nums[len(nums) - 4 + i] - nums[i]
                answer = min(answer, difference)

            return(answer)
        