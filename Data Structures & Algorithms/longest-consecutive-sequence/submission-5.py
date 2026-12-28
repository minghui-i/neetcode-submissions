class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_length = 0
        hashset = set()

        for num in nums:
            hashset.add(num)
        
        # # brute force
        # for num in hashset:
        #     length = 1
        #     curr_num = num
        #     while curr_num + 1 in hashset:
        #         length += 1
        #         curr_num += 1
        #     max_length = max(max_length, length)

        for num in hashset:
            length = 1
            curr_num = num
            if curr_num - 1 not in hashset:
                while curr_num + 1 in hashset:
                    length += 1
                    curr_num += 1
                max_length = max(max_length, length)
        
        return max_length


        