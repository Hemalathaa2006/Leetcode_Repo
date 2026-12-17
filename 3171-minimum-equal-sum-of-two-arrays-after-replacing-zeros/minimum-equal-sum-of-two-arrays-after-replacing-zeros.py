class Solution(object):
    def minSum(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: int
        """
        sum1 = sum(nums1)
        sum2 = sum(nums2)

        zero1 = nums1.count(0)
        zero2 = nums2.count(0)

        minimum1 = sum1 + zero1
        minimum2 = sum2 + zero2

        if minimum1 == minimum2:
            return minimum1

        elif minimum1 < minimum2:

            if zero1 == 0:
                return -1
            else:
                return minimum2

        else:

            if zero2 == 0:
                return -1
            else:
                return minimum1
        