class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        result = 0
        maxLen = len(nums)
        numsSet = set(nums)

        for num in nums:
            currResult = 1
            for i in range(1, maxLen):
                if num - 1 in numsSet:
                    break
                if (num + i) in numsSet:
                    currResult += 1
                else:
                    break

            if currResult > result:
                result = currResult


        return result
        