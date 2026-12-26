class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ''

        for string in strs:
            length = len(string)
            encoded += str(length) + '#' + string
        
        return encoded

    def decode(self, s: str) -> List[str]:
        ptr1 = 0
        ptr2 = 0

        result = []

        while ptr1 < len(s):
            length = 0
            
            while s[ptr2] != '#':
                ptr2 += 1
            
            length = int(s[ptr1:ptr2])

            ptr1 = ptr2 + 1

            string = s[ptr1:ptr1 + length]
            result.append(string)

            ptr1 += length 
            ptr2 = ptr1

        return result

            
