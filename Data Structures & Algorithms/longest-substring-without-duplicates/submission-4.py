class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = {}
        left = 0
        res = 0

        for right, char in enumerate(s):
            if char in seen:
                left = max(left, seen[char] + 1)

            seen[char] = right
            res = max(res, right - left + 1)

        return res