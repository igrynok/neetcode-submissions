class Solution:

    def encode(self, strs: List[str]) -> str:

        outcome = ""
        for s in strs:
            outcome += str(len(s)) + "%" + s
        return outcome


    def decode(self, s: str) -> List[str]:
    
        result = []
        i = 0
        while i < len(s):
            current = ""
            while s[i] != "%":
                current += s[i]
                i += 1
            i += 1
            length = int(current)
            result.append(s[i : i + length])
            i += length
            current = ""

        return result
            

        
        
