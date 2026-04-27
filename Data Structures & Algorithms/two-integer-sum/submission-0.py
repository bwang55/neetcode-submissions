class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        toIdx = {}
        for i in range(len(nums)):
            toFind = target - nums[i]
            if toFind in toIdx:
                return [toIdx[toFind], i]
            toIdx[nums[i]] = i
        return []