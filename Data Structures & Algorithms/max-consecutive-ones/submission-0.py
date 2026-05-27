class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        out = 0
        cur = 0
        for n in nums:
            if n == 1:
                cur += 1
                out = max(out, cur)
            else:
                cur = 0
        return out