class Solution(object):
    def minChanges(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        diff = [0] * (k + 2)
        n = len(nums)
        pairs = n // 2

        for i in range(pairs):
            a = nums[i]
            b = nums[n - 1 - i]

            low = min(a, b)
            high = max(a, b)

            current = high - low
            limit = max(high, k - low)

            diff[0] -=1
            diff[limit + 1] += 1
            diff[current] -= 1
            diff[current + 1] += 1

        changes = 2 * pairs
        answer = float('inf')

        for i in range(k + 1):
            changes += diff[i]
            answer = min(answer, changes)

        return(answer)
        