from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        hashmap = defaultdict(int)

        for num in nums:
            hashmap[num] += 1
    
        arr = []

        for num, val in hashmap.items():
            arr.append((val, num))

        arr = sorted(arr, reverse=True)

        result = []

        for i in range(k):
            result.append(arr[i][1])
        
        return result