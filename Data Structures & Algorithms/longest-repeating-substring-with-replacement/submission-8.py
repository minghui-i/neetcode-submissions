from collections import deque

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        max_length = 0
        left = 0 
        right = 0

        hashmap = {}

        while (right < len(s)):
            c = s[right]

            hashmap[c] = hashmap.get(c, 0) + 1

            while (right - left + 1 - max(hashmap.values()) > k):
                hashmap[s[left]] -= 1
                left += 1

            max_length = max(max_length, right - left + 1)
            right += 1
        
        return max_length




        
        # tolerance = k
        # max_length = 0
        # ptr = 0
        # hashmap = {}
        # curr_char = s[0]
        # prev_start = 0
        
        # queue = deque()
        # queue.append(0)

        # while ptr < len(s) and queue:
        #     c = s[ptr]

        #     if (c != curr_char):
        #         tolerance -= 1
        #         queue.append(ptr)

        #         while (tolerance < 0 and prev_start != ptr):
        #             hashmap[curr_char] -= 1
        #             prev_start += 1
                
        #         if (tolerance < 0):
        #             ptr = queue.popleft()
        #             tolerance = k
        #             curr_char = s[ptr]
        #             prev_start = ptr
        #             continue

        #     hashmap[curr_char] = hashmap.get(curr_char, 0) + 1
        #     max_hashmap = max(hashmap.values())
        #     max_length = max(max_length, max_hashmap)
        #     ptr += 1

        # return max_length

            



      




        