class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        hashset = set()

        right = 0
        max_length = 0
        left = 0

        while right < len(s):
            c = s[right]

            while c in hashset:
                hashset.remove(s[left])
                left += 1

            hashset.add(c)
            right += 1
            max_length = max(max_length, len(hashset))

        return max_length
        