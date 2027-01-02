class Solution:
    def topKFrequent(self, nums, k):
        a = {}

        for i in nums:
            if i in a:
                a[i] = a[i] + 1
            else:
                a[i] = 1

        b = sorted(a, key=a.get, reverse=True)

        return b[:k]