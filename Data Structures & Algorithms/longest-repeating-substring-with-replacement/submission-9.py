class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        right = 0
        max_len = 0

        hashmap = {}

        while (right < len(s)):
            c = s[right]

            hashmap[c] = hashmap.get(c, 0) + 1

            while (right - left + 1 - max(hashmap.values()) > k):
                hashmap[s[left]] -= 1
                left += 1

            max_len = max(max_len, right - left + 1)
            right += 1

        return max_len
        