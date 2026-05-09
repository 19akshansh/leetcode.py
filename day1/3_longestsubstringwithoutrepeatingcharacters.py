class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        Xset = set()
        left = 0
        max_length = 0

        for right, char in enumerate(s):

            while char in Xset:
                Xset.remove(s[left])
                left += 1

            Xset.add(char)

            max_length = max(max_length, right - left + 1)

        return max_length