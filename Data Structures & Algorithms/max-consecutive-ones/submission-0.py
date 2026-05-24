class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max = 0
        sum = 0
        for num in nums:
            if num == 0:
                sum = 0
            else:
                sum += 1
                if sum >= max:
                    max = sum
        return max
                