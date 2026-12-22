class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        def frequency(s):
            result = [0] * 26

            for c in s:
                result[ord(c) - ord('a')] += 1
                
            return result

        hashmap = {}
        
        for s in strs:
            freq = frequency(s)
            freq = tuple(freq)
            
            if freq in hashmap.keys():
                hashmap[freq].append(s)
            else:
                hashmap[freq] = [s]

        result = []

        for arr in hashmap.values():
            result.append(arr)

        return result
            