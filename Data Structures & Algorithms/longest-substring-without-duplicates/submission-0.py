class Solution:
    def lengthOfLongestSubstring(self, s):
        a = set()
        left = 0
        count = 0

        for right in range(len(s)):
            while s[right] in a:
                a.remove(s[left])
                left = left + 1

            a.add(s[right])

            count = max(count, right - left + 1)

        return count