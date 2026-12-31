class Solution:
    def twoSum(self, nums, target):
        d = {}

        for i in range(len(nums)):
            n = target - nums[i]

            if n in d:
                return [d[n], i]
            else:
                d[nums[i]] = i